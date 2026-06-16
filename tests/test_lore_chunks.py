"""Tests for all lore markdown files in the mystery-detective plugin.

Mirrors ai-gm-fantasy-rpg/tests/test_lore_chunks.py.
"""
from pathlib import Path

import pytest

from tests.conftest import PLUGIN_ROOT


def test_all_rules_md_files_chunk():
    from ai_gm.lore.chunker import chunk_file
    rules_dir = PLUGIN_ROOT / "lore" / "rules"
    md_files = sorted(rules_dir.glob("*.md"))
    assert len(md_files) == 4, f"Expected 4 rule files, found {len(md_files)}"
    for path in md_files:
        chunks = chunk_file(path)
        assert len(chunks) >= 1, f"{path.name} produced 0 chunks"
        for c in chunks:
            assert c.type == "rule", f"{path.name}: chunk type {c.type} != 'rule'"


def test_seed_overview_produces_four_or_more_chunks():
    from ai_gm.lore.chunker import chunk_file
    overview = PLUGIN_ROOT / "lore" / "seeds" / "haberton-1923" / "overview.md"
    assert overview.exists(), f"Missing {overview}"
    chunks = chunk_file(overview)
    assert len(chunks) >= 4, f"overview.md produced {len(chunks)} chunks, expected ≥4"


def test_all_seed_faction_files_chunk():
    from ai_gm.lore.chunker import chunk_file
    factions_dir = PLUGIN_ROOT / "lore" / "seeds" / "haberton-1923" / "factions"
    md_files = sorted(factions_dir.glob("*.md"))
    assert len(md_files) == 7, f"Expected 7 faction files, found {len(md_files)}"
    for path in md_files:
        chunks = chunk_file(path)
        assert len(chunks) == 1, f"{path.name} produced {len(chunks)} chunks, expected 1"
        assert chunks[0].type == "faction"


def test_all_seed_region_files_chunk():
    from ai_gm.lore.chunker import chunk_file
    regions_dir = PLUGIN_ROOT / "lore" / "seeds" / "haberton-1923" / "regions"
    md_files = sorted(regions_dir.glob("*.md"))
    assert len(md_files) == 6, f"Expected 6 region files, found {len(md_files)}"
    for path in md_files:
        chunks = chunk_file(path)
        assert len(chunks) == 1, f"{path.name} produced {len(chunks)} chunks, expected 1"
        assert chunks[0].type == "location", f"{path.name}: type={chunks[0].type} != 'location'"


def test_all_seed_character_files_chunk():
    from ai_gm.lore.chunker import chunk_file
    chars_dir = PLUGIN_ROOT / "lore" / "seeds" / "haberton-1923" / "characters"
    md_files = sorted(chars_dir.glob("*.md"))
    assert len(md_files) == 5, f"Expected 5 character files, found {len(md_files)}"
    for path in md_files:
        chunks = chunk_file(path)
        assert len(chunks) == 1, f"{path.name} produced {len(chunks)} chunks, expected 1"
        assert chunks[0].type == "character"


def test_total_lore_chunk_count_is_at_least_27():
    from ai_gm.lore.chunker import chunk_file
    total = 0
    for path in (PLUGIN_ROOT / "lore" / "rules").glob("*.md"):
        total += len(chunk_file(path))
    seed_dir = PLUGIN_ROOT / "lore" / "seeds" / "haberton-1923"
    total += len(chunk_file(seed_dir / "overview.md"))
    for sub in ("factions", "regions", "characters"):
        for path in (seed_dir / sub).glob("*.md"):
            total += len(chunk_file(path))
    assert total >= 27, f"Total chunks {total} < 27"
