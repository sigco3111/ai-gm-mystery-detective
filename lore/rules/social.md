## [CHUNK: rule -- interrogation]
# triggers: interrogation, witness, questioning
# priority: 1

Context
In 1920s Britain the act of questioning is a social art as much as a forensic one. A detective must read status, preserve decorum, and yet extract contradiction. The following outlines four recognised approaches, guidance for when to shift tone, and a simple d20 mechanic for in-play resolution.

Approaches
- Gentle (soft question). Use when a witness is nervous, grieving, or socially inferior. Make a Persuasion check (d20 + empathy modifier) against DC 10. Success: witness offers extra detail. Failure: witness clams up, -1 to next check.
- Direct (matter-of-fact). Use with peers or those bound by civic duty. Persuasion or Insight (player choice) vs DC 12. Success: straightforward answers. Failure: minor evasions.
- Firm (pressure). Raised voice, sharp questions, implied consequence. Intimidation check (d20 + presence) vs DC 14. Success: witness reveals withheld fact or admits uncertainty. Failure: witness resents and requires apology to regain rapport (-2 social bonus to others until mended).
- Confrontational (accusatory). Employed when you hold evidence and must corner a suspect. Use only after firm approach fails or when evidence allows. Attack with Evidence: roll d20 + evidence modifier against suspect's composure DC (10 + circumstance). Success may break a witness: see "When to break a witness."

When to break a witness
Breaking a witness is an escalation with social cost. Consider:
- Certainty of cause (strong corroboration).
- Standing of the witness (low standing eases social blowback).
- Presence of peers or press (raises risk).
Mechanic: if the detective chooses to press to breaking, roll Intimidation or Evidence (d20 + modifier) vs Will DC (12 + social standing modifier). On a natural 20 the witness breaks and confesses a key truth; on a natural 1 the witness becomes hostile and will refuse further cooperation.

Notes on conduct
Politeness is a tool. Address the witness properly, remove immediate threat of shame where possible, and use silence as a lever. In a drawing-room, a brusque method will cost points of public standing.

## [CHUNK: rule -- persuasion_and_pressure]
# triggers: persuasion, pressure, deception_trap
# priority: 2

Principles
Persuasion in the classical mystery blends civility and artifice. The detective builds trust, then applies pressure or a carefully laid deception to force contradiction. Rules below provide method and d20 resolution.

Building trust
- Begin with small affirmations, shared references (local cricket club, recent war service), and a sympathetic ear. Gain a Trust token per successful Persuasion check (d20 + charm) vs DC 11. Each Trust token grants +1 to future Persuasion or Deception rolls with that person.

Lying to catch a lie
- The detective may plant a falsehood to elicit correction. This is Deception vs Insight contest: roll Deception (d20 + guile) vs witness Insight (d20 + composure). If Deception wins, the witness may reveal the correction, producing a clue. Use sparingly; social cost if witnessed.

False-confession trap
- A staged scenario where facts are presented suggesting an accomplice already confessed. Requires preparation and an Evidence roll (d20 + preparation) vs DC 13. If successful, pressured suspects may admit involvement to avoid harsher perceived consequences. Failure risks legal or social scandal.

"I know you did it" gambit
- A blunt claim designed to force a reaction. Use only when you possess at least one corroborating fact. Mechanic: roll Presence (d20 + presence) vs Will (d20 + composure). Success: target flinches, granting a +2 Insight on subsequent checks. Failure: target demands proof and social standing drops by 1.

Ethics and period notes
Deception is effective but dangerous in 1920s society; libel, scandal and the gentleman's code may bar certain tactics. Use legal caution when trapping the high-born.

## [CHUNK: rule -- deception_detection]
# triggers: detect_deception, body_language, microexpressions
# priority: 2

Overview
Detecting falsehood in the 1920s playbook combines observation and method. Many signs are unreliable; treat them as soft evidence that must be corroborated. The following are commonly cited indicators with mechanical guidance.

Signs and mechanics
- Body language. Fidgeting, posture shifts, withdrawn hands. These grant a minor Insight hint: roll Insight (d20 + observation) vs DC 11 to interpret; success yields a +1 clue modifier. Failure yields no penalty, only noise.
- Eye contact. Too steady or evasive gaze was noted by period manuals. Roll Insight vs DC 12. Note: cultural and class norms alter baseline; high-born may maintain impassive gaze without deceit.
- Micro-expressions. Contemporary texts prize them though they are often unreliable. Treat as fleeting clues: if Insight roll (d20 + keen_eye) exceeds DC 15, record a transient emotion (fear, contempt) that may guide questioning.
- The long pause. A deliberate pause can indicate fabrication as the mind searches for a story. On noticing, the detective may gain a free follow-up question with +2 to Persuasion.
- Sweating, breath changes. In the period these were taken as signs but may be caused by heat, nerves, or rum. Roll Medicine or Observation (d20 + familiarity) vs DC 13 to infer stress related to deceit rather than physical cause.

Reliability clause
Explicitly mark all deception cues as circumstantial. Mechanics grant leads, not convictions. In scenes involving servants or the very genteel, adjust DCs upward by 2 to account for trained restraint.

## [CHUNK: rule -- social_class_and_manners]
# triggers: class, manners, address, servant
# priority: 1

Context and social hazard
In 1920s Britain class directs conversation. The detective must adopt appropriate forms of address and adjust expectations according to rank. Missteps cause offence, lost testimony, or concealment.

Address and tone
- Servants: address politely but without familiarity. Use titles (Mr., Mrs., Miss) sparingly with servants; the butler expects businesslike restraint. A Persuasion check vs DC 10 gains practical detail; failure risks curt refusal.
- Nobility and gentry: accord titles and defer outwardly. Direct accusations may require patronage or evidence. Use Evidence or Influence checks (d20 + standing) vs DC 14 to secure an audience. A failed approach may close doors.
- Peers: match tone and avoid condescension. A failed class etiquette roll (d20 + tact) vs DC 12 reduces cooperation by one notch.

Class affects testimony
- Servants possess proximity to facts but loyalty often shields employers. A successful Loyalty contest (d20 + persuasion vs DC 13) may pierce that loyalty, or else the servant will offer only surface facts.
- Gentleman's code. Many of the upper classes will not speak ill of their own; treat refusals as potential deception but demand corroboration before accusing.

Mechanical modifiers
- When questioning across class lines, apply +/- modifiers: +2 Insight when interviewing a servant about domestic details; -2 Persuasion when addressing nobility with blunt questions; +1 to social standing checks when behaving with proper etiquette.

Notes
Never force a servant into public shame; the period's social consequences are severe and may close off entire households to investigation.

## [CHUNK: rule -- building_rapport]
# triggers: rapport, drinking, sympathetic_ear
# priority: 3

Purpose
Rapport is the currency of information. In the 1920s, decorum, shared civility, and a dram at the club open confidences that a formal interrogation cannot.

Techniques
- Shared interests. Mention of common service in the war, a local club, or a mutual acquaintance can grant an immediate +2 to Persuasion for the scene. Roll Persuasion (d20 + charm) vs DC 11 to establish.
- The sympathetic ear. Allow the witness to speak without interruption for one minute; grant a Trust token on a successful Insight (d20 + patience) vs DC 10.
- Drinking together. Offering a drink reduces inhibitions. Mechanic: Consent required; if accepted, grant -1 to Will for one subsequent check (simulate lowered reserve). Beware alcohol and scandal with the respectable.
- Identifying the talker. Some individuals will gossip, others will be reticent. Make an Observation roll (d20 + intuition) vs DC 12 to identify the likely talker in a group. Success lets you address right person for greater yield.

Gender and period roles
Gender shapes acceptable approaches. Ladies of standing require distinct manners; pressing them publicly is frowned upon. Women may, however, use social networks to reveal facts indirectly. Mechanics: when engaging women of the era, shift Persuasion to Gossip/social influence rolls (d20 + social) vs DC 12 rather than blunt Intimidation.

Final note
The social rules favour subtlety. Use rapport to convert silence into disclosure, and remember that in 1920s Britain reputation and decorum can be as compelling as evidence.
