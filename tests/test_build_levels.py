import json
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from build_levels import build_levels  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures" / "projets"
ALL_STEPS = ["enonce", "explorer", "tests", "duel", "rapport"]


@pytest.fixture
def levels():
    return build_levels(FIXTURES)


def test_builds_ten_levels_in_order(levels):
    assert [l["id"] for l in levels] == list(range(10))
    assert levels[1]["title"] == "coder ses propres modèles"


def test_title_drops_project_prefix(levels):
    assert levels[3]["title"] == "ce tir sera-t-il un but ?"
    assert levels[0]["slug"] == "pokedex"


def test_subtitle_is_first_paragraph_plain_text(levels):
    assert levels[2]["subtitle"].startswith("Durée : environ 2 semaines.")
    assert "**" not in levels[2]["subtitle"]


def test_level_zero_has_no_duel(levels):
    assert "duel" not in levels[0]["steps"]
    assert levels[1]["steps"] == ALL_STEPS


def test_html_has_no_h1(levels):
    for level in levels:
        assert "<h1" not in level["html"]
        assert "<p>" in level["html"]


def test_never_reads_corriges(tmp_path):
    shutil.copytree(FIXTURES, tmp_path / "projets")
    (tmp_path / "projets" / "02_joueurs" / "corrige.py").write_text("SECRET = 1")
    (tmp_path / "projets" / "02_joueurs" / "notes.md").write_text("SECRET")
    levels = build_levels(tmp_path / "projets")
    assert "SECRET" not in json.dumps(levels)


def test_build_fails_if_level_count_changes(tmp_path):
    shutil.copytree(FIXTURES, tmp_path / "projets")
    shutil.rmtree(tmp_path / "projets" / "09_final_trail")
    with pytest.raises(ValueError):
        build_levels(tmp_path / "projets")


def test_guide_is_built_from_markdown():
    from build_levels import build_guide
    guide = build_guide(Path(__file__).resolve().parents[1] / "content" / "guide.md")
    assert guide["title"] == "Guide du parcours"
    for anchor in ['id="duel"', 'id="fonctions"', 'id="classes"', 'id="classes-abstraites"']:
        assert anchor in guide["html"]
    assert "<h1" not in guide["html"]
    assert "class ModeleDeBase" in guide["html"] or "ModeleDeBase" in guide["html"]
