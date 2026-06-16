Schemas  ai-gm-mystery-detective

This plugin does NOT define its own JSON schemas. It reuses the canonical schemas from the ai-gm core.

Reference: ../ai-gm/schemas/

The seed.json for this plugin must conform to the following schema files from the core. Each file listed below is the canonical shape used by the game master plugin system.

- state.json  top-level state shape
- event.json  event payload shape for advance_turn
- entity.json  entity shape
- lore_chunk.json  chunk shape produced by markdown chunker

Mystery specifics

The mystery-detective seed uses three entity types defined by the core entity schema:

- faction, for groups or households (examples: Haverton Household, Greymoor Constabulary)
- character, for named people (examples: Detective Marcus Aldridge, the Butler)
- province, for geographic or location groupings used for manor and surrounding areas

Clues, suspects, alibis, and timelines are GM-narrative concepts and live in lore markdown only. They are encoded as prose chunks in the lore index, not as state entities. When authoring seed lore, keep investigative details in markdown files so the core lore_chunk.json shape is used to index and reference them.

If you need to extend or adapt shapes for game-specific functionality, extend the core schemas in ../ai-gm/schemas/ and reference them from your seed.json. Prefer reuse over duplication to stay compatible with ai-gm tooling.

See the ai-gm core schemas for precise field definitions and validation rules.

Authoring tips

- Keep state entities minimal and canonical; put descriptive, scene-setting text in lore markdown so the chunker can index investigative material.
- Validate seed.json against the core schemas during CI to catch compatibility issues early.
- When adding new entity kinds, document the reason and map how lore chunks reference them so GMs and tooling stay consistent.
