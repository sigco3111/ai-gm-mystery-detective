"""Tests for the haberton-1923 seed against the ai-gm state schema.

Mirrors ai-gm-fantasy-rpg/tests/test_seed_validates.py.
"""
import json
import re

import pytest


def test_seed_json_validates_against_state_schema(seed_payload):
    from ai_gm.state.validation import validate_and_parse
    state = validate_and_parse("state", seed_payload)
    assert state.game_id == "haberton-1923"
    assert state.schema_version == 1
    assert state.turn == 0
    assert len(state.entities) == 18


def test_seed_template_json_validates(template_payload):
    from ai_gm.state.validation import validate_and_parse
    payload = dict(template_payload)
    payload["game_id"] = "demo-template"
    payload["created_at"] = "2026-06-15T00:00:00Z"
    payload["entities"] = [
        {
            "id": "faction_demo",
            "type": "faction",
            "name": "Demo Faction",
            "attributes": {"government": "household"},
        }
    ]
    state = validate_and_parse("state", payload)
    assert state.game_id == "demo-template"


def test_seed_entity_ids_match_strict_pattern(seed_payload):
    pattern = re.compile(r"^[a-z0-9_-]+$")
    for entity in seed_payload["entities"]:
        assert pattern.match(entity["id"]), f"id '{entity['id']}' violates the strict id pattern"


def test_seed_entity_type_breakdown(seed_payload):
    counts = {}
    for entity in seed_payload["entities"]:
        counts[entity["type"]] = counts.get(entity["type"], 0) + 1
    assert counts == {"faction": 7, "character": 5, "province": 6}, f"Got {counts}"


def test_seed_cross_references_resolve(seed_payload):
    ids = {e["id"] for e in seed_payload["entities"]}
    errors = []
    for entity in seed_payload["entities"]:
        attrs = entity.get("attributes", {})
        for ref_key in ("ruler_id", "location_id", "controller_id"):
            ref = attrs.get(ref_key)
            if ref is not None and ref not in ids:
                errors.append(f"{entity['id']}.{ref_key}={ref} (not found)")
    assert not errors, "Dangling references:\n  " + "\n  ".join(errors)


def test_seed_faction_stats_and_resources_in_range(seed_payload):
    for entity in seed_payload["entities"]:
        if entity["type"] != "faction":
            continue
        attrs = entity["attributes"]
        for stat, val in attrs.get("stats", {}).items():
            assert 0 <= val <= 100, f"{entity['id']}.stats.{stat}={val} out of [0,100]"
        for res, val in attrs.get("resources", {}).items():
            assert isinstance(val, int) and val >= 0, f"{entity['id']}.resources.{res}={val} not non-neg int"
        faction_ids = {e["id"] for e in seed_payload["entities"] if e["type"] == "faction"}
        for other, val in attrs.get("diplomatic_relations", {}).items():
            assert -100 <= val <= 100, f"{entity['id']}.diplomatic_relations.{other}={val} out of [-100,100]"
            assert other in faction_ids, f"{entity['id']}.diplomatic_relations.{other} -> unknown faction"
