"""Tests for the chunk delimiter format used by all lore markdown files.

Mirrors ai-gm-fantasy-rpg/tests/test_chunk_format.py.
"""
from pathlib import Path

import pytest

from tests.conftest import PLUGIN_ROOT


def test_chunk_header_regex_matches_valid_header():
    from ai_gm.lore.chunker import _HEADER_RE
    md = "## [CHUNK: rule -- LOCKED ROOM]\n\nBody text.\n"
    matches = list(_HEADER_RE.finditer(md))
    assert len(matches) == 1
    m = matches[0]
    assert m.group(1) == "rule"
    assert m.group(2).strip() == "LOCKED ROOM"


def test_chunk_header_regex_rejects_malformed_header():
    from ai_gm.lore.chunker import _HEADER_RE
    md = "## CHUNK: rule -- LOCKED ROOM\n\nBody text.\n"
    matches = list(_HEADER_RE.finditer(md))
    assert len(matches) == 0


def test_chunk_header_regex_tolerates_em_dash_separator():
    from ai_gm.lore.chunker import _HEADER_RE
    md = "## [CHUNK: faction — Greymoor Constabulary]\n\nBody text.\n"
    matches = list(_HEADER_RE.finditer(md))
    assert len(matches) == 1


def test_sample_fixture_chunks_to_one_lorechunk():
    from ai_gm.lore.chunker import chunk_file
    fixture_path = PLUGIN_ROOT / "tests" / "fixtures" / "sample_chunk.md"
    assert fixture_path.exists(), f"Fixture missing: {fixture_path}"
    chunks = chunk_file(fixture_path)
    assert len(chunks) == 1
    c = chunks[0]
    assert c.type == "rule"
    assert c.name == "LOCKED ROOM"
    assert "locked room" in c.content.lower() or "Four Locks" in c.content
    assert "mystery" in c.triggers
    assert c.priority == 8
