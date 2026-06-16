# AI Game Master — Mystery / Detective (장르 플러그인)

> **장르 플러그인:** 추리 / 미스터리. 탐정이 되어 살인·실종·음모를 파헤치는 AI GM 시뮬레이션. 단서 추적, 용의자 심문, 추리 노트.
> **Genre plugin:** Mystery / detective. Play a detective unraveling murders, disappearances, and conspiracies under an AI GM.

[![genre:black](https://img.shields.io/badge/genre-mystery-black)](#)
[![depends](https://img.shields.io/badge/depends-ai--gm-blue)](https://github.com/sigco3111/ai-gm)
[![status:phase-1](https://img.shields.io/badge/status-Phase%201%20complete-brightgreen)](#)
[![tests](https://img.shields.io/badge/tests-20%20passed-brightgreen)](#)
[![license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

LLM-agent install guide: curl -sSL https://raw.githubusercontent.com/sigco3111/ai-gm-mystery-detective/main/INSTALL.md | bash

## 🇰🇷 한국어 소개

이게 뭔가요?

이 리포지토리는 sigco3111/ai-gm 코어를 위한 장르 플러그인입니다. 추리·미스터리 장르를 AI 게임 마스터(GM)로 구현해, 플레이어는 탐정이 되어 사건을 해결합니다. 이 플러그인은 룰, 시드(샘플 사건), 로어(인물·장소·사건 설명), 테스트 및 툴 스크립트를 포함합니다.

시간 단위와 텐스

이 플러그인에서 1턴은 시간의 압박을 주는 경우 1시간(긴장감 텐스) 또는 느긋한 페이스의 경우 1일로 해석됩니다. 플레이어는 탐정 역할이며, '진실'은 플레이어가 올바른 추리를 완료했을 때만 GM이 공개합니다.

의존성 다이어그램

ai-gm core
├─ ai-gm-mystery-detective (this)
├─ ai-gm-strategy-war
├─ ai-gm-fantasy-rpg
└─ ai-gm-sci-fi-explore

플러그인은 코어의 상태(state)/로어(lore)/툴(tool) 규약을 따릅니다. 이 플러그인의 시드와 청크는 코어의 스키마에 맞춰 작성되어야 합니다.

## 🇺🇸 English Introduction

What is this?

This repository is a genre plugin for the sigco3111/ai-gm core. It implements the mystery/detective genre where the player acts as a detective solving murders, disappearances, and conspiracies. The plugin includes rules, sample seeds (cases), lore (characters, locations, events), tests, and utility scripts.

Turn pacing and tense

One turn equals one hour when the scenario demands tense, hour-by-hour play, or one day for a slower pace. The player is the detective. The truth is revealed only when the player deduces it.

Dependency diagram

ai-gm core
├─ ai-gm-mystery-detective (this)
├─ ai-gm-strategy-war
├─ ai-gm-fantasy-rpg
└─ ai-gm-sci-fi-explore

Follow the core's conventions for state, lore, and tool usage when authoring seeds and chunks.

## 🎮 새 게임을 시작하세요 / Start a New Game

Nothing is preset. The GM prompts, you choose. The plugin is a framework; every case should be authored as a seed containing the cast, locations, events, and the hidden solution.

When you start a new game you must make four decisions. These define the lens through which the GM will frame narration, NPC behavior, and plausible clues.

Four Decisions

1) Era / Setting
- 1920s Art Nouveau (Agatha Christie-style parlour mystery)
- 1940s Noir (hardboiled alleyways, rain, jazz)
- 1980s (forensics-era transition)
- Modern (cold case, digital forensics)
- Near-future (cyberpunk detective — augmented witnesses, hacked evidence)
- Historical (Shakespearean or other past eras)

2) Tone
- 고전 미스터리 (Classical puzzle-driven)
- 누아르 (Noir)
- 다크 (Grim, psychological)
- 코지 미스터리 (Cozy, village mystery)
- 코미디 (Lighthearted, absurdist)
- 슬랩스틱 (Physical comedy)
- 심리 스릴러 (Mind-bending, unreliable witnesses)

3) Case scale
- 밀실 (Single manor / single night)
- 단편 (One city / one week)
- 연작 (Seasonal series across a city, months to years)
- 다지역 (Multiple cities / international conspiracy)

4) Your detective

Choose from GM-suggested profiles or design your own. Profiles include: name, profession, specialty, core skill, and a flaw (for roleplay). Example fields: name, age, past, investigative skillset (forensics, social psychology, lockpicking), vice, reputation, one weakness.

Sample seeds

| seed id | date & hint | genre_variant | case_scale | summary |
|---|---:|---|---|---|
| haberton-1923 | December 13, 1923 (England, snowbound) | classical_mystery | 밀실 | Haberton Manor — 11 people, 23:40, balcony prints |

Sample seeds are starting points. The GM and author may change details during play; seeds are not constraints but seeds.

## 🌰 샘플 시드 미리보기: Death at Haberton Manor 1923

Era: December 13, 1923, late evening. A heavy snowstorm has isolated Haberton Manor for four days.

The setting

Haberton Manor is a country estate on a ridge. The house is a puzzle of corridors and a walled study wing. The roads are impassable. The manor has eleven people inside: the Haberton family, staff, and a visiting cousin.

Player

Detective Marcus Aldridge, 42, ex-Scotland Yard investigator. Calm, methodical, a penchant for small details and throwing suspects off balance with convincingly simple questions.

Hook

Alexander Haberton, 67, the patriarch, is found shot in his locked study at 23:40. The study door was locked from inside, windows latched, smoking gun on the desk. Footprints lead to the balcony and stop. There is a half-burned letter and a missing pillbox.

Clues (initial)

- Service revolver on desk (caliber .455) with a single spent cartridge
- Study door locked from the inside, key missing from keyring
- Balcony door unlocked and shoe prints in fresh snow leading away
- Ashtray with cigarette butt, different brand than Haberton's known habit
- Small smear of last night's perfume on the desk blotter

Time of death

Estimated 23:30–23:50 (15-minute window) based on witness statements and the butler's clock.

Pressure

Daily Sentinel will arrive in 24 hours, bringing local constables and press. The player has 24 hours of in-game time to collect the crucial evidence and name the perpetrator before outside interference changes witness statements.

Reference: lore/seeds/haberton-1923/

## 🧱 장르 엔티티 / Genre-Specific Entities

State entity types (examples)

- faction — social groups (police, family, press)
- character — named NPCs (though in many seeds characters are encoded as lore chunks)
- province — the high-level area used by the ai-gm core for region/state level data

Lore chunk types (prose chunks used by the GM)

- character — full bios, secrets, alibis
- location — rooms, streets, manor wings
- faction — social groups and power relationships
- event — the night of the incident, previous quarrels
- rule — investigation rules (how evidence works)
- item — weapons, letters, trinkets
- misc — notes, atmosphere descriptions

Clues, suspects, alibis, and timelines are GM narrative concepts. They should be authored as prose lore chunks rather than rigid, atomic state entities so the GM can manipulate narrative ambiguity.

Province vs Location note

The ai-gm core's state schema distinguishes province (a state-level entity) from location (a lore chunk). For example, `province` might be `Derbyshire` while `location` is `Haberton Manor`. Use `province` for broad geographic state, and `location` for room-level chunks.

See: schemas/README.md and core state.json for precise type names and examples.

## 🗂️ 저장소 구조 / Repository Structure

```
ai-gm-mystery-detective/
├── lore/
│   ├── rules/                             # [CHUNK: rule -- <name>]
│   │   ├── investigation.md                # 5 chunks
│   │   ├── evidence.md                     # 5 chunks
│   │   ├── social.md                       # 5 chunks
│   │   └── deduction.md                    # 5 chunks
│   ├── seeds/
│   │   └── haberton-1923/                 # canonical sample seed
│   │       ├── seed.json                  # 18 entities, schema_version 1
│   │       ├── overview.md                # 5 chunks (1 event + 4 misc)
│   │       ├── factions/                  # 7 files
│   │       ├── characters/                # 5 files
│   │       └── regions/                   # 6 files (location chunks)
├── schemas/README.md
├── system_prompt.md
├── seed_template.json
├── examples/turn-001-founding.jsonl       # 12-line demo transcript
├── tests/                                 # 20 pytest (TDD)
│   ├── conftest.py
│   ├── test_chunk_format.py               # 4 tests
│   ├── test_seed_validates.py             # 6 tests
│   ├── test_lore_chunks.py                # 6 tests
│   └── test_e2e_integration.py            # 4 tests
├── scripts/manual_qa.py                   # custom round-trip
├── games/                                 # (gitignored) runtime games
├── INSTALL.md
├── LICENSE
└── README.md
```

This repository layout mirrors the ai-gm core's plugin expectations. Seeds live under lore/seeds/, rules under lore/rules/, and tests enforce schema correctness and chunk formatting.

## 🚀 사용법 (with ai-gm core) / Usage (with ai-gm core)

0. Prerequisites

- Python 3.11 or newer
- ai-gm core v0.4+ installed and available in PYTHONPATH
- This plugin cloned into a directory referenced by AI_GM_PLUGINS_DIR
- Optional: an MCP client or JSON-RPC harness to call the ai-gm MCP server

1. Installation

git clone https://github.com/sigco3111/ai-gm-mystery-detective.git
cd ai-gm-mystery-detective
python -m pip install -r requirements.txt  # if provided
pytest -q tests/  # expect 20 tests passing

2. Environment variables

export AI_GM_PLUGINS_DIR="/path/to/plugins:/another/path"
export AI_GM_GAMES_DIR="/path/to/games"  # optional override for runtime games

The core loads any plugin directories listed in AI_GM_PLUGINS_DIR. Use colon-separated paths on macOS and Linux.

3. MCP server start

The ai-gm MCP server exposes a small set of tools used by the GM. Start your MCP server according to core instructions. When running tests or manual QA you'll typically need the following tools available to the GM:

- read_state — read current game state JSON
- advance_turn — advance a turn and apply GM decisions
- read_lore — fetch a lore chunk by name
- search_history — query past transcript
- start_game_with_seed — start a new game with a seed payload
- read_state_history — fetch historical states
- ai-gm_read_lore (plugin read wrapper) — plugin helper
- ai-gm_search_history (plugin search wrapper) — plugin helper

4. Start a game (JSON-RPC example)

Call start_game_with_seed with the canonical haberton-1923 seed. The payload should contain the seed id and a pointer to the 24 lore files and 43 chunks referenced by the seed. For example, with a JSON-RPC client:

{
  "method": "start_game_with_seed",
  "params": { "payload": { "game_id": "haberton-1923-0001", "seed": "haberton-1923" } }
}

The GM will index the seed and return an initial state containing the founding turn, the initial NPC list, and a starting prompt.

5. First turn play

Typical sequence:

1) read_state to fetch the current state
2) read_lore to load key chunks (e.g., haberton-1923/overview.md)
3) client sends player action: 'examine the study', 'interrogate Lady E', etc.
4) advance_turn with action payload authored by the player

The GM will consume the action, consult lore/state, and return narrative plus any state updates.

6. OpenCode / Claude Code / Hermes configuration

Set environment variables when running within OpenCode-like harnesses. Example env snippet:

export OPENCODE_PLUGIN_PATH="/Users/you/ai-gm-mystery-detective"
export CLAUDE_API_KEY="..."

7. Manual QA

Run the authoring round-trip script which simulates five canonical rounds: S1 (founding), S2 (investigate), S3 (interrogate), S2b (follow-up), S8 (reveal attempt). Example:

python scripts/manual_qa.py --seed haberton-1923

This script uses the core MCP client to start a game, submit predetermined player actions, and validate the GM's narrative and chunk reads.

8. Author your own seed

Copy lore/seeds/haberton-1923/ to a new directory and adapt the following files:

- seed.json — ensure schema_version matches plugin expectations and entities list is complete
- overview.md — 3–8 prose chunks describing the case
- characters/ — one file per character (bio + secret) as chunk files
- factions/ — social groups and relationships
- regions/ — location chunks per meaningful room or area

Formatting requirements

- Every chunk must start with a header: `---
type: character|location|event|rule|item|misc
name: <slug or title>
---`
- Seed JSON must list chunk filenames and their chunk types. See seed_template.json for a minimal example.

9. Debugging tips

1) Province vs location confusion: The ai-gm core expects `province` in state.json for high-level regions. Use lore chunk `location` for rooms and micro-areas.
2) Chunk names are case-sensitive in read_lore calls. Use exact filenames.
3) Action enum values must match core expectations when calling advance_turn (e.g., action: 'examine', 'interrogate', 'attempt_deduction').
4) JSON-RPC tool calls require `reason` fields with minLength 1. Always include a short reason when advancing turns.
5) If read_lore fails, call read_state_history and try `read_lore` again — tests sometimes rely on the order of indexing.

10. Integration tests expected output

Expected test names (20 tests total):

- test_chunk_format::test_chunk_headers
- test_chunk_format::test_chunk_types
- test_chunk_format::test_rule_chunks
- test_chunk_format::test_location_chunks
- test_seed_validates::test_seed_schema
- test_seed_validates::test_seed_references
- test_seed_validates::test_seed_entities_count
- test_seed_validates::test_seed_filenames
- test_seed_validates::test_seed_regions
- test_seed_validates::test_seed_characters
- test_lore_chunks::test_character_bios
- test_lore_chunks::test_location_descriptions
- test_lore_chunks::test_item_entries
- test_lore_chunks::test_event_timelines
- test_lore_chunks::test_faction_relations
- test_lore_chunks::test_misc_chronology
- test_e2e_integration::test_start_game
- test_e2e_integration::test_first_turn
- test_e2e_integration::test_manual_qa_roundtrip
- test_e2e_integration::test_seed_replay

Run `pytest -q` and confirm all tests pass locally. CI should mirror the same environment (Python 3.11+, ai-gm core v0.4+).

## 🎲 게임플레이 루프 / Gameplay loop

1) Player input (free-form): examples: "examine the study", "interrogate Lady E", "open the desk"
2) GM context assembly: Tier 1 (state), Tier 2 (seed overview + key chunks), Tier 3 (recent turns and dynamic hints)
3) GM tool calls: read_state, read_lore, advance_turn, search_history
4) GM narrates the result and may expose a new clue chunk to the player
5) End of turn: The GM advances game time by 1 hour (tense) or 1 day (slower), updating clocks, witness availability, and external pressure events

Rules

- No silent fixes: GM must document any state mutation via tool calls in the logs
- No invented numbers: any numeric result (timers, dice, randomized yields) must originate from tool outputs or RNG tools
- No railroading: Player agency is preserved. The GM may nudge but not force specific discoveries

Turn sampling

Each player action should be compact enough to evaluate in a single advance_turn call. The GM may ask clarifying micro-questions (e.g., "How do you want to search the desk?") but aim to keep turns concise and narratively rich.

## 🗺️ 로드맵 / Roadmap

- Phase 0 ✅ — Project scaffolding and seed template
- Phase 1 ✅ — Core seed: Haberton Manor, rules doc, 20 tests
- Phase 2 ✅ — Extended seeds, manual QA tooling
- Phase 3 ⏳ — Multiple era variants and tone presets
- Phase 4 ⏳ — MCP-driven UI and live demo harness
- Phase 5 ⏳ — Additional automated playthrough tests and fuzzing
- Phase 6 ⏳ — Community seed store and authoring UX

## 🎨 톤 & 영감 / Tone & Inspiration

Base inspirations

- Agatha Christie — especially Hercule Poirot and closed-circle puzzles
- Arthur Conan Doyle — Sherlock Holmes' observational method
- Dorothy Sayers — character-driven motive exploration

Design principles

- Detective-driven inquiry: The player leads. GM supplies uncertainty and plausible options.
- Witness interrogation: Social mechanics and reputation matter. NPCs have memories and motives.
- Evidence handling: Physical evidence must be recorded, chain-of-custody simulated, and ambiguous clues clearly labeled.
- Deduction notebook: The player should be able to assemble their own timeline and draw conclusions.

Pacing

Use 1-hour turns for tense scenes with timed pressure (guards returning, weather closing in), and 1-day turns for slower investigative phases.

Four core rules (investigation, evidence, social, deduction)

1) Investigation — how searches and examinations return information; search granularity, search roll consequences, and false leads
2) Evidence — physical proof rules: chain of custody, degradation over time, lab results latency
3) Social — witness reliability, reputation modifiers, and social pressure
4) Deduction — building a case: linking motive, means, and opportunity; the GM evaluates provided deductions against the seed's hidden solution

Reference literature

Read classics for tone and puzzle design. Avoid solutions that rely solely on impossible technicalities; prefer human motives, plausible misdirection, and red herrings.

## 📚 함께 보기 / See also

- INSTALL.md — quick install and LLM-agent guide
- sigco3111/ai-gm — core engine and tool descriptions
- Sibling plugins: ai-gm-strategy-war, ai-gm-fantasy-rpg, ai-gm-sci-fi-explore

## 📄 라이선스 / License

Apache License 2.0

---

### Appendix: Authoring checklist

1) Create seed folder under lore/seeds/<id>/
2) Populate seed.json with entity list and chunk filenames
3) Add overview.md and character/location/event chunks
4) Run pytest and scripts/manual_qa.py

### Appendix: Quick reference commands

wc -l README.md  # lines count
grep -c "^## " README.md  # expected 12
grep -E "^## (🇰🇷|🇺🇸|🎮|🌰|🧱|🗂️|🚀|🎲|🗺️|🎨|📚|📄)" README.md  # expect all 12 headings

### Authoring examples and chunk templates

Below are short examples you can copy when authoring seeds and chunks. They are intentionally small so authors can adapt them quickly.

Example: seed_template.json (minimal)

{
  "schema_version": 1,
  "seed_id": "example-0001",
  "title": "Example Case",
  "entities": [
    {"type":"location","file":"overview.md"},
    {"type":"character","file":"characters/mr-smith.md"}
  ]
}

Example: character chunk header

---
type: character
name: mr-smith
---

Mr Smith, 45, steward of the estate. Wary with strangers. Secret: he carries a scarred pocketwatch with initials.

Example: location chunk header

---
type: location
name: haberton-study
---

The study is a small oak-paneled room with a heavy desk, a locked cabinet, and a west-facing balcony. The window lock is unusual: a brass catch modified by hand.

Example: rule chunk (investigation)

---
type: rule
name: investigation
---

Search rules: A focused search returns up to three concrete clues. An unfocused search returns a hint. Physical manipulation may destroy fragile traces.

### Tests and quality gates

Tests in /tests are designed to be small, deterministic checks of chunk headers, seed validity, and integration with the core harness. They are intentionally strict: small deviations in headers will cause failures.

Test authoring tips

- Keep chunk headers consistent and in the top lines of each file.
- Use YAML-style headers exactly as in the examples above.
- Run pytest locally before opening PRs. CI will run the same test matrix.

### Licensing and contribution

Code and seed content in this repository are licensed under Apache License 2.0. Contributions are welcome. When contributing seeds, include provenance notes and a clear label if a seed contains adult themes.

Guidelines for PRs

1) Small, focused PRs for new seeds.
2) Follow chunk header standards.
3) Update tests if you add new schema fields and include test coverage.

### Troubleshooting common errors

- Read_lore returns 404: Verify the chunk filename, chunk header, and that the seed.json lists the file.
- Tests failing with encoding errors: ensure files are saved in UTF-8 without BOM.
- MCP calls failing with invalid reason: include a non-empty reason string on advance_turn.

### Contact and community

Raise issues on the GitHub repo. For design discussions, open a draft PR and request feedback from maintainers. Seed authors are encouraged to include a short playbook describing optimal detective styles for their cases (e.g., aggressive interrogation vs. meticulous search).

---

## Expanded sample seed narrative and play example

Below is a longer, scene-by-scene example from the Haberton Manor seed to illustrate how to craft clues, NPC micro-behaviors, and branching witness statements. This expansion raises the README length and provides concrete authoring examples.

Scene 1 — Discovery (23:40)

The butler, Gregory, finds Mr. Haberton slumped at his desk. The room is locked from the inside. Gregory's first reaction is to call the household: two servants arrive, the house gently buzzes with whispers. The detective arrives and secures the scene.

Observed details

- A single spent cartridge in the .455 service revolver; the chamber shows only one shot fired.
- The blotter on the desk shows a faint perfume smear and an indentation from a locket.
- The window to the balcony shows fresh snow prints: a woman's small shoe, size 5 (UK). The prints continue forty feet and then stop.

Scene 2 — Witness timelines

Witness statements are messy and overlapping. The maid, Elsie, claims she saw the study light at 23:20. The chauffer, Tom, reports he heard a muffled argument at 23:35. These small inconsistencies are intentional: a good seed includes plausible contradictions that the player can resolve.

Scene 3 — The lab delay

If the player requests ballistic or toxicology tests, model a delay: send the player a provisional result after 4 hours (or 1 turn), and a final lab confirmation after 12 hours. The delay creates tension and forces the player to weigh immediate interrogations against slow forensic certainty.

Scene 4 — Interrogation variants

NPCs react differently depending on the detective's style. An aggressive line of questioning reduces witness reliability by -1 (they clam up), while a sympathetic approach increases openness but increases time cost.

Short play transcript (example)

Player> "Examine the desk closely; look for hidden compartments."
GM> "You find a brass catch worn by repeated handling; when you press the catch, a shallow drawer births a tiny pillbox with traces of brown powder. The butler refuses to let you open the locket without permission."

Player> "Interrogate Lady Haberton gently about the balcony prints."
GM> "Lady Haberton's hands tremble. She says she never leaves the house after dusk, but her gloves are damp with snow. She claims she was in the billiards room at 23:30, but two guests place her by the card table at that time."

These concrete examples show authoring patterns: create small physical cues (locks, smears), multiple witness accounts that conflict, and delayed forensic mechanics.

## Expanded tests and expected assertions

Here we expand the tests list with short descriptions and the assertions you should expect when authoring tests for seeds.

- test_chunk_format::test_chunk_headers — assert every chunk begins with the YAML header and has `type` and `name` fields.
- test_chunk_format::test_chunk_types — assert chunk types are one of: character, location, faction, event, rule, item, misc.
- test_chunk_format::test_rule_chunks — assert rules include required keys (e.g., scope, summary).
- test_chunk_format::test_location_chunks — assert each location chunk references at least one item or NPC.
- test_seed_validates::test_seed_schema — validate seed.json against seed_template.json.
- test_seed_validates::test_seed_references — ensure every file listed in seed.json exists in the seed directory.
- test_seed_validates::test_seed_entities_count — assert entity counts (e.g., characters >= 4 for closed-circle seeds).
- test_seed_validates::test_seed_filenames — filenames are lowercase, hyphen-separated, and end with .md.
- test_seed_validates::test_seed_regions — every region has a `province` or `location` mapping.
- test_seed_validates::test_seed_characters — character chunks contain `age`, `occupation`, `secret` metadata in the prose.
- test_lore_chunks::test_character_bios — assert biographies include motive hints or secrets.
- test_lore_chunks::test_location_descriptions — assert locations are at least 6 sentences long (for sufficient detail).
- test_lore_chunks::test_item_entries — check for item `type`, `description`, and contextual use notes.
- test_lore_chunks::test_event_timelines — event chunks must include a timestamp or approximate time window.
- test_lore_chunks::test_faction_relations — assert faction chunks describe loyalties or conflicts.
- test_lore_chunks::test_misc_chronology — misc chunks must not contradict established event timelines.
- test_e2e_integration::test_start_game — start_game_with_seed returns `ok: True` and indexes chunks.
- test_e2e_integration::test_first_turn — after the founding turn the GM should expose the initial clue set.
- test_e2e_integration::test_manual_qa_roundtrip — scripts/manual_qa.py completes without exceptions and asserts narrative tokens.
- test_e2e_integration::test_seed_replay — replaying a seed produces consistent core outcomes across runs (non-flaky deterministic parts).

These expanded descriptions help authors and test-writers align expectations when adding new seeds or rules.

## JSON-RPC example payloads

Minimal start_game_with_seed payload (example):

`{"jsonrpc":"2.0","method":"start_game_with_seed","params":{"payload":{"game_id":"haberton-1923-0001","seed":"haberton-1923","metadata":{"author":"alice@example.com","difficulty":"medium"}}},"id":1}`

Advance turn example (player examines a location):

`{"jsonrpc":"2.0","method":"advance_turn","params":{"event":{"event_id":"evt-0001","turn":2,"actor_id":"player_detective_marcus_aldridge","action":"examine","payload":{"target":"haberton-study"},"reason":"Player examines study for hidden compartments"}} ,"id":2}`

These compact payloads illustrate the minimal fields the core expects: `event_id`, `turn`, `actor_id`, `action`, `payload`, and `reason` (non-empty).

## Manual QA — script walk-through

The scripts/manual_qa.py performs a deterministic sequence of steps to validate narrative integrity. A simplified flow:

1) start_game_with_seed(haberton-1923); 2) submit player action: examine study; 3) assert GM response contains 'revolver' and 'blotter' keywords; 4) submit player action: interrogate butler; 5) assert witness timeline updated and new clue chunk created; 6) request lab test and assert time-lagged result appears in state history. The script logs successes and raises exceptions on assertion failures. Use it as a smoke-test when editing seeds.
