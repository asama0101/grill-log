"""plugin-rules.md の E1・E2 の検査。"""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "grill-log"
SKILLS = sorted(PLUGIN.glob("skills/*/SKILL.md"))
TEXTS = SKILLS + sorted(PLUGIN.glob("skills/*/references/*.md"))
README_ORDER = ["機能", "導入方法", "使い方", "設定", "困ったとき", "ライセンス"]


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert m, "frontmatter がない"
    return dict(
        line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
    ), text[m.end() :]


def test_skills_exist():
    assert {p.parent.name for p in SKILLS} == {"grill", "doctor"}


def test_frontmatter_name_matches_directory():
    for p in SKILLS:
        meta, _ = frontmatter(read(p))
        assert meta["name"].strip() == p.parent.name
        assert meta["description"].strip()


def test_description_within_limit():
    for p in SKILLS:
        meta, _ = frontmatter(read(p))
        assert len(meta["description"].strip()) <= 1536


def test_no_absolute_paths_or_skill_dir():
    for p in TEXTS:
        t = read(p)
        assert "${CLAUDE_SKILL_DIR}" not in t, p
        assert not re.search(r"[A-Za-z]:\\\\?[A-Za-z]", t.replace("~\\.claude", "")), p


def test_no_relative_links_in_skills():
    for p in TEXTS:
        text = re.sub(r"```.*?```", "", read(p), flags=re.S)  # 例のコードブロックは除く
        for target in re.findall(r"\]\(([^)]+)\)", text):
            assert target.startswith("http"), (p, target)


def test_plugin_root_references_exist():
    for p in TEXTS:
        for rel in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^\s`)]+)", read(p)):
            assert (PLUGIN / rel).exists(), (p, rel)


def test_skill_body_within_limits():
    for p in SKILLS:
        _, body = frontmatter(read(p))
        assert len(body.splitlines()) <= 500, p
        assert len(body) <= 6000, (p, len(body))


def test_version_only_in_plugin_json():
    plugin = json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json"))
    assert re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"])
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    assert all("version" not in p for p in market["plugins"])


def test_plugin_json_required_fields():
    plugin = json.loads(read(PLUGIN / ".claude-plugin" / "plugin.json"))
    for key in ["name", "version", "description", "license", "repository", "keywords"]:
        assert plugin[key]
    assert plugin["author"]["name"].endswith(" contributors")


def test_marketplace_points_to_plugin():
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    assert market["name"] == "grill-log"
    assert market["owner"]["name"].endswith(" contributors")
    entry = market["plugins"][0]
    assert entry["name"] == "grill-log"
    assert (ROOT / entry["source"]).is_dir()
    assert entry["source"].startswith("./")


def test_required_files_exist():
    for rel in ["NOTICE", ".claude-plugin/plugin.json"]:
        assert (PLUGIN / rel).is_file(), rel
    for rel in [
        "README.md",
        "LICENSE",
        "CLAUDE.md",
        "docs/development.md",
        ".gitignore",
    ]:
        assert (ROOT / rel).is_file(), rel


def test_distributed_files_are_tracked():
    out = subprocess.run(
        ["git", "ls-files", "--others", "--", "plugins", ".claude-plugin"],
        cwd=ROOT,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        check=True,
    )
    assert out.stdout == ""


@pytest.mark.skipif(shutil.which("claude") is None, reason="claude がない")
def test_plugin_validate_strict():
    subprocess.run(
        [shutil.which("claude"), "plugin", "validate", str(PLUGIN), "--strict"],
        stdin=subprocess.DEVNULL,
        check=True,
    )


def test_doctor_is_manual_only():
    meta, _ = frontmatter(read(PLUGIN / "skills" / "doctor" / "SKILL.md"))
    assert meta["disable-model-invocation"].strip() == "true"


def test_readme_chapter_order():
    text = read(ROOT / "README.md")
    chapters = [h for h in re.findall(r"^## (.+)$", text, re.M)]
    order = [README_ORDER.index(h) for h in chapters]
    assert order == sorted(order)
    assert len(chapters) == len(set(chapters))
    assert len(text.splitlines()) <= 140


def test_readme_image_exists():
    for target in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", read(ROOT / "README.md")):
        assert (ROOT / target).is_file(), target


def test_svg_has_no_script_or_external_url():
    for svg in (ROOT / "docs" / "images").glob("*.svg"):
        t = read(svg)
        assert "<script" not in t
        assert "http://" not in t.replace("http://www.w3.org/2000/svg", "")
        assert "https://" not in t
