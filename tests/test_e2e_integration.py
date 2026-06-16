"""End-to-end tests: load the haberton-1923 seed into ai-gm core and exercise the tool chain.

Mirrors ai-gm-fantasy-rpg/tests/test_e2e_integration.py.
"""
import json

import pytest

from tests.conftest import PLUGIN_ROOT


def test_e2e_start_game_from_seed_creates_state_file(tmp_games_dir, seed_payload):
    from ai_gm.state.store import StateStore
    from ai_gm.tools.start_game import start_game_logic

    store = StateStore(tmp_games_dir)
    result = start_game_logic(payload=seed_payload, store=store)

    assert result["ok"] is True, f"start_game failed: {result.get('error')}"
    assert result["game_id"] == "haberton-1923"

    state_file = tmp_games_dir / "haberton-1923" / "state.json"
    assert state_file.exists(), f"state.json not written to {state_file}"
    on_disk = json.loads(state_file.read_text())
    assert on_disk["game_id"] == "haberton-1923"
    assert len(on_disk["entities"]) == 18


def test_e2e_advance_first_turn_succeeds(tmp_games_dir, seed_payload):
    from ai_gm.state.store import StateStore
    from ai_gm.tools.start_game import start_game_logic
    from ai_gm.tools.advance_turn import advance_turn_logic

    store = StateStore(tmp_games_dir)
    start_result = start_game_logic(payload=seed_payload, store=store)
    assert start_result["ok"] is True

    event = {
        "event_id": "ev-e2e-001",
        "turn": 0,
        "actor_id": "character_detective_marcus_aldridge",
        "action": "custom",
        "payload": {"region": "province_haverton_manor", "verb": "arrive"},
        "reason": "Detective Aldridge arrives at Haberton Manor to investigate.",
    }
    advance_result = advance_turn_logic(game_id="haberton-1923", event=event, store=store)
    assert advance_result.get("ok") is True, f"advance_turn failed: {advance_result.get('error')}"
    assert advance_result["turn"] == 1

    on_disk = json.loads((tmp_games_dir / "haberton-1923" / "state.json").read_text())
    assert on_disk["turn"] == 1
    assert any(e.get("event_ref") == "ev-e2e-001" for e in on_disk.get("event_log", []))


def test_e2e_read_lore_finds_haverton_household_chunk(tmp_games_dir):
    from ai_gm.lore.chunker import chunk_file
    from ai_gm.tools.read_lore import read_lore_logic

    game_id = "haverton-household-chunk-test"
    game_dir = tmp_games_dir / game_id
    game_dir.mkdir(parents=True, exist_ok=True)
    lore_dir = game_dir / "lore"
    lore_dir.mkdir(exist_ok=True)
    src = PLUGIN_ROOT / "lore" / "seeds" / "haberton-1923" / "factions" / "faction_haverton_household.md"
    lore_dir.joinpath("world.md").write_text(src.read_text(encoding="utf-8"), encoding="utf-8")

    chunks = chunk_file(lore_dir / "world.md")
    assert len(chunks) >= 1
    hh_chunks = [c for c in chunks if "하버튼 가솔" in c.name]
    assert len(hh_chunks) == 1, f"Expected 1 Haverton Household chunk, found {len(hh_chunks)}"
    assert hh_chunks[0].type == "faction"

    result = read_lore_logic(
        game_id=game_id,
        chunk_name="하버튼 가솔 (Haverton Household)",
        root=tmp_games_dir,
    )
    assert result["ok"] is True, f"read_lore failed: {result.get('error')}"
    assert "Haverton" in result["chunk"]["content"] or "하버튼" in result["chunk"]["content"]


def test_e2e_read_state_history_shows_audit(tmp_games_dir, seed_payload):
    from ai_gm.state.store import StateStore
    from ai_gm.tools.start_game import start_game_logic
    from ai_gm.tools.advance_turn import advance_turn_logic
    from ai_gm.tools.read_state_history import read_state_history_logic

    store = StateStore(tmp_games_dir)
    start_result = start_game_logic(payload=seed_payload, store=store)
    assert start_result["ok"] is True

    event = {
        "event_id": "ev-e2e-audit",
        "turn": 0,
        "actor_id": "character_detective_marcus_aldridge",
        "action": "custom",
        "payload": {"note": "audit test"},
        "reason": "Test audit entry.",
    }
    advance_result = advance_turn_logic(game_id="haberton-1923", event=event, store=store)
    assert advance_result["ok"] is True, f"advance_turn failed: {advance_result.get('error')}"

    history = read_state_history_logic(game_id="haberton-1923")
    assert history["ok"] is True
    assert history["count"] >= 1
    assert any(e.get("event_id") == "ev-e2e-audit" for e in history["entries"])
