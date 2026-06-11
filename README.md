# AI Game Master — Mystery / Detective (장르 플러그인)

> **장르 플러그인:** 추리 / 미스터리. 탐정이 되어 살인·실종·음모를 파헤치는 AI GM 시뮬레이션. 단서 추적, 용의자 심문, 추리 노트.
> **Genre plugin:** Mystery / detective. Play a detective unraveling murders, disappearances, and conspiracies under an AI GM. Track clues, interrogate suspects, build a deduction notebook.

[![Genre](https://img.shields.io/badge/genre-mystery%20%2F%20detective-black)](#🎮-새-게임을-시작하세요)
[![Depends on](https://img.shields.io/badge/depends%20on-ai--gm-blue)](#요구사항)
[![Status](https://img.shields.io/badge/status-MVP%20planning-yellow)](#로드맵)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue)](#라이선스)

---

## 🇰🇷 한국어 소개

### 이게 뭔가요?

이 저장소는 [`sigco3111/ai-gm`](https://github.com/sigco3111/ai-gm) **장르 비종속 공통 엔진 위에 얹는 장르 플러그인**입니다. 공통 인프라(MCP 서버, 메모리, RAG, 검증)는 ai-gm에서 가져오고, 이 repo는 장르 콘텐츠만 담습니다:

- 미스터리의 JSON 스키마 (suspects / clues / alibis / locations / evidence / timeline)
- 추리 톤에 맞춘 GM 시스템 프롬프트
- **시작 가능한 샘플 시드** (예: 1923년 대도시 한 겨울밤)
- **사용자 정의 시드**를 만드는 도구와 가이드
- 샘플 lore (도시 / 시대 / 법의학 / 사회 계층 / 사건 종류)

플레이어는 **탐정 1인**. AI GM이 **용의자, 증인, 사건, 도시, 진실**을 운영합니다 — **플레이어가 추리해내야 비로소 진실이 공개**됩니다. 1턴 = 1시간(긴장) 또는 1일, 무한 진행.

### 의존성

**반드시 [`sigco3111/ai-gm`](https://github.com/sigco3111/ai-gm) 코어를 먼저 설치**하세요. 이 저장소만으로는 동작하지 않습니다.

```
ai-gm (공통 엔진) ← ai-gm-strategy-war (장르 1: 전략/전쟁)
                  ← ai-gm-fantasy-rpg (장르 2: 판타지)
                  ← ai-gm-sci-fi-explore (장르 3: SF)
                  ← ai-gm-mystery-detective (이 repo, 장르 4: 미스터리)
```

---

## 🇺🇸 English

### What is this?

This is a **genre plugin** for the [`sigco3111/ai-gm`](https://github.com/sigco3111/ai-gm) genre-agnostic engine. The core engine (MCP server, memory, RAG, validation) lives in `ai-gm`. This repo adds only genre-specific content:

- Genre-specific JSON schemas (suspects, clues, alibis, locations, evidence, timeline)
- GM system prompt tuned for mystery/detective tone
- **Sample seeds** you can play right away (e.g. a winter night in a 1920s metropolis)
- **Tools & guides for crafting your own seed**
- Sample lore (city, era, forensics, social class, case types)

The player is **a single detective**. The AI GM operates **suspects, witnesses, the case, the city, the truth** — and **the truth is only revealed when the player deduces it**. 1 turn = 1 hour (tense) or 1 day, infinite progression.

### Dependency

**You must first install [`sigco3111/ai-gm`](https://github.com/sigco3111/ai-gm) core.** This repo alone cannot run.

```
ai-gm (core engine) ← ai-gm-strategy-war (genre 1: strategy/war)
                  ← ai-gm-fantasy-rpg (genre 2: fantasy)
                  ← ai-gm-sci-fi-explore (genre 3: sci-fi)
                  ← ai-gm-mystery-detective (this repo, genre 4: mystery)
```

---

## 🎮 새 게임을 시작하세요 / Start a New Game

> **시작할 때 미리 정해진 설정은 없습니다. 게임 시작 시 GM이 당신에게 물어보고, 당신이 결정합니다.**
>
> **Nothing is preset. When you start, the GM will ask you and you'll decide.**

GM이 먼저 던지는 질문은 단 하나 — **"어떤 게임을 플레이하시겠어요?"**

The GM opens with a single question — **"What kind of game do you want to play?"**

### 4가지 결정 사항 / Four Decisions

| # | 결정 / Decision | 옵션 (예시) / Options (examples) |
|---|---------|------|
| 1 | **시대 / 배경** / **Era / Setting** | 1920s 아르 누보 (Poirot풍) / 1940s 누아르 (하드보일드) / 1980s 추리물 (법의학 도입) / 현대 (Cold Case) / 근미래 (Cyberpunk Detective) / 역사 (셰익스피어 시대 등) |
| 2 | **톤** / **Tone** | 고전 미스터리 (우아, 논리) / 누아르 (암울, 도덕 모호) / 다크 (잔혹) / 코지 미스터리 (힐링) / 코미디 / 슬랩스틱 / 심리 스릴러 |
| 3 | **사건 규모** / **Case scale** | 밀실 (1저택, 1밤) / 단편 (1도시, 1주) / 연작 (1도시, 1년+) / 다지역 (여러 도시/국가) |
| 4 | **당신의 탐정** / **Your detective** | GM이 추천한 프로필 중 선택 — 또는 직접 설계 (이름, 직업, 전문 분야, 결함) |

**모르겠으면?** GM이 "추천 사건"을 제시하거나, 샘플 시드를 추천해줍니다.

**Don't know?** The GM will offer a "recommended case" or point you to a sample seed.

### 샘플 시드 (바로 시작 가능) / Sample Seeds (play immediately)

미리 만들어진 시드 중 골라도 됩니다 — 결정 4가지를 한 번에 단축:

| 시드 / Seed | 시대 / Era | 톤 / Tone | 사건 규모 / Scale | 사건 / Case |
|------|------|------|------|------|
| **하버튼 저택의 죽음 1923** (Death at Haberton Manor 1923) | 1920s 영국 | 고전 미스터리 | 밀실 | 폭설에 갇힌 저택, 총탄 한 발, 시신 한 구 |
| _(더 많은 샘플 시드 추가 예정)_ | | | | |

샘플 시드는 **그냥 시작점**입니다 — 본게임에 들어서면 톤·규칙·세계관은 GM이 자유롭게 변주할 수 있어요.

Sample seeds are just **starting points** — once the game begins, the GM may freely riff on tone, rules, and world.

### 직접 시드 만들기 (고급) / Craft Your Own Seed (advanced)

`lore/seeds/`에 직접 YAML/JSON을 작성해 완전히 새로운 세계를 던져줄 수도 있습니다. `seed_template.json`을 참고하세요.

You can also drop your own YAML/JSON into `lore/seeds/` to hand the GM a fully custom world. See `seed_template.json` for the schema.

---

## 🌰 샘플 시드 미리보기: 하버튼 저택의 죽음 1923 / Sample Seed Preview: Death at Haberton Manor 1923

> **이건 *하나의 예시*일 뿐입니다. 위 "새 게임을 시작하세요" 섹션의 옵션으로 당신이 무엇이든 정할 수 있어요.**
>
> **This is *one* example. The "Start a New Game" section above lets you pick anything you want.**

1923년 12월, 잉글랜드 북부. 4일 전부터 폭설. **하버튼 저택** — 런던에서 은퇴한 사업가 알렉산더 하버튼의 별장. 가족·하인·손님 합쳐 11명이 갇혀 있습니다. 어젯밤 23시 40분, 총소리 한 발. 알렉산더가 서재에서 쓰러져 있습니다. 시신 옆에 권총 1자루 — 그러나 5시간 전 마지막 손님이 떠난 뒤, 외부 침입은 *불가능*합니다.

December 1923, northern England. Snowbound for four days. **Haberton Manor** — the country estate of retired London financier Alexander Haberton. 11 people trapped inside — family, servants, guests. Last night at 23:40, a single gunshot. Alexander lies dead in the study. A revolver beside him — but no outsider could have entered since the last guest left, five hours ago.

**당신의 자리 / Your seat:** 1인 탐정 (플레이어 정의 가능). 하버튼 저택 응접실에 도착 — 사건 통보 후 2시간.

**Your seat:** a single detective (player-defined). Arrived at the manor drawing room — 2 hours after the call.

**시작 조건 / Starting conditions:**
- 사망자 / Victim: 알렉산더 하버튼 (사업가, 67세)
- 용의자 / Suspects: 10명 (저택 내 인물 전원, 사망자 본인 제외)
- 공개된 단서 / Revealed clues: 총기, 서재 문 잠김 안 됨, 시계가 23:40에서 멈춤, 발코니 눈 위 발자국 1줄
- 사건 시간 / Time of death: 23:30~23:50 (15분 구간)
- 날씨 / Weather: 폭설 계속, 외부 출입 0
- 진행 중 압력 / Active pressure: 신문 기자가 24시간 안에 도착 예정

전체 시드 파일은 `lore/seeds/haberton-1923/`에서 확인 (Phase 1 추가).

Full seed files in `lore/seeds/haberton-1923/` (Phase 1).

---

## 🧱 장르 엔티티 / Genre-Specific Entities

> **이 스키마는 "플레이 가능한 모든 시나리오"의 공통 부분집합입니다.** 시드마다 일부 필드가 추가/오버라이드될 수 있습니다.
>
> **This schema is the common subset of all playable scenarios.** Individual seeds may add or override fields.

```json
{
  "case": {
    "id": "<case_id>",
    "name": "...",
    "victim": "<character_id>|null",
    "crime_type": "murder|disappearance|theft|conspiracy|arson|...",
    "time_of_crime": "stardate | turn | timestamp",
    "location": "<location_id>",
    "status": "open|solved|unsolved|cold"
  },
  "characters": {
    "<character_id>": {
      "name": "...",
      "role": "suspect|witness|expert|victim|player|...",
      "occupation": "...",
      "traits": ["...", "..."],
      "secrets": ["...", "..."],
      "relationship_to_victim": "...",
      "current_location": "<location_id>",
      "trust_in_player": 0-100
    }
  },
  "locations": {
    "<location_id>": {
      "name": "...",
      "type": "room|building|outdoor|neighborhood|...",
      "layout": "...",
      "current_occupants": ["<character_id>", "..."]
    }
  },
  "clues": [
    {
      "id": "<clue_id>",
      "description": "...",
      "discovered": false,
      "found_at_turn": null,
      "found_at_location": "<location_id>",
      "implications": ["...", "..."],
      "reliability": 0-100
    }
  ],
  "alibis": [
    {
      "suspect": "<character_id>",
      "claimed_location": "<location_id>",
      "claimed_time": "...",
      "verified": false,
      "verification_status": "unverified|confirmed|contradicted"
    }
  ]
}
```

전체 스키마는 Phase 1에서 `schemas/`에 들어갑니다.

Full schema lives in `schemas/` (Phase 1).

---

## 🗂️ 저장소 구조 / Repository Structure

```
ai-gm-mystery-detective/
├── lore/                       # 정적 세계관 + 청크 (Git 추적)
│   ├── rules/                  # [CHUNK: rules] (장르 공통, 핀 고정)
│   │   ├── investigation.md    # 수사 흐름, 단서 규칙
│   │   ├── interrogation.md    # 심문 기법
│   │   ├── forensics.md        # 시대별 법의학 한계
│   │   └── deduction.md        # 추리 노트 / 결론 도출
│   ├── seeds/                  # 시작 가능한 시드 모음 (각 시드 = 디렉토리)
│   │   ├── haberton-1923/      # [CHUNK: seed]
│   │   │   ├── seed.json       # 시드 정의
│   │   │   ├── suspects/
│   │   │   ├── locations/
│   │   │   ├── clues/
│   │   │   ├── timeline.md
│   │   │   └── overview.md
│   │   └── _template/          # 새 시드 작성용 템플릿
│   └── _shared/                # 시드 간 공유 청크
│
├── schemas/                    # 장르 스키마 (Phase 1)
├── system_prompt.md            # GM 행동 규약 (특히: 진실은 추리 후 공개)
├── seed_template.json          # 새 시드 작성 가이드
├── games/                      # (gitignored) 실제 진행 게임
│   └── .gitkeep
├── examples/                   # 샘플 트랜스크립트
│   └── turn-001-arrival.jsonl
├── LICENSE
└── README.md
```

---

## 🚀 빠른 시작 / Quick Start (목표)

```bash
# 1. 코어 + 이 플러그인 클론 / Clone core + this plugin
git clone https://github.com/sigco3111/ai-gm.git
git clone https://github.com/sigco3111/ai-gm-mystery-detective.git

# 2. 코어 설치 / Install core
cd ai-gm && pip install -e ".[dev]" && cd ..

# 3. MCP 서버를 에이전트에 등록 / Register MCP server
#    (OpenCode / Claude Code / Hermes 설정 — ai-gm/docs/ 참조)

# 4. 에이전트에게 / Tell your agent:
#    "Start a new game of ai-gm-mystery-detective"
#    → GM이 "어떤 게임을 플레이하시겠어요?" 라고 물어봄
#    → The GM will ask "What kind of game do you want to play?"
```

---

## 🎲 게임플레이 루프 / Gameplay Loop (per turn)

1. **플레이어 입력** — 자유 자연어 (예: "서재를 다시 본다 — 시계가 멈춘 이유부터" / "아내 클라라를 심문한다")
2. **GM 컨텍스트 조회** — Tier 1 (최근 턴) + Tier 2 (공개된 단서, 용의자 상태) + Tier 3 (관련 lore RAG)
3. **GM 도구 호출** — `search_location`, `interrogate_suspect`, `verify_alibi`, `discover_clue`, `advance_turn` 등
4. **GM 서술** — 도구 결과를 바탕으로 묘사, **임의로 단서 ❌ / 진실 ❌** (도구가 결정)
5. **턴 종료** — 트랜스크립트 저장, 필요 시 자동 요약 트리거

**No silent fixes.** 도구 실패 시 GM은 플레이어에게 정직하게 알리고 대기.

**The truth is silent until deduced.** GM은 플레이어가 명시적으로 추리 결론을 제출하기 전까지 진짜 범인을 *공개하지 않습니다*. 단서/증거/알리바이만 공개.

**The truth is silent until deduced.** The GM will not reveal the actual culprit until the player explicitly submits a deduction conclusion. Only clues, evidence, and alibis are revealed.

**No silent fixes.** If a tool fails, the GM tells the player honestly and waits for input.

---

## 🗺️ 로드맵 / Roadmap

| Phase | 범위 / Scope | 상태 / Status |
|-------|-------------|------------|
| **0. 계획** | 아키텍처, README, 시드 시스템 설계 | ✅ 진행 중 |
| **1. 시드 시스템** | `seed_template.json` + `lore/seeds/haberton-1923/` (샘플 1개) | 🔜 다음 |
| **2. 스키마** | 장르별 JSON 스키마 (ai-gm 코어에 등록) | 🔜 다음 |
| **3. 샘플 시드 2~3** | 시드 옵션 확장 (예: 누아르 1947, 근미래 2087) | ⏳ |
| **4. 추리 검증 도구** | `submit_deduction` MCP 도구 (결론 채점) | ⏳ |
| **5. 샘플 플레이** | 50턴 진행 가능한 샘플 | ⏳ |

---

## 🎨 톤 & 영감 / Tone & Inspiration

**고전 미스터리 (Poirot / Christie풍)** 가 기본 톤이지만, 시드에서 다른 톤을 지정하면 GM이 그대로 따릅니다.

- **Agatha Christie** (Murder on the Orient Express, And Then There Were None) — 밀실, 우아, 논리
- **Disco Elysium** — 현대 탐정 RPG, 심리, 도덕
- **Return of the Obra Dinn** — 단서 추적 퍼즐
- **LA Noire** — 시대 분위기, 심문
- **The Wire** — 절차적·현실적, 거시 음모
- **명탐정 코난** — 추리 + 현대 + 일본

**플레이어 권리가 최우선입니다.** GM은 플레이어가 추리하기 전까지 진실을 *알려주지 않습니다*. 사건은 *당신이 풀어야 풀립니다*.

**Classic mystery (Poirot / Christie style) is the *default* tone** — but if you pick a different tone in the seed, the GM follows your lead.

- **Agatha Christie** (Murder on the Orient Express, And Then There Were None) — locked room, elegant, logical
- **Disco Elysium** — modern detective RPG, psychology, morality
- **Return of the Obra Dinn** — clue-tracking puzzle
- **LA Noire** — period atmosphere, interrogation
- **The Wire** — procedural realism, macro conspiracy
- **Detective Conan** — deduction + modern + Japan

**Player agency is paramount.** The GM does not reveal the truth until the player deduces it. The case is *yours to solve*.

---

## 📚 함께 보기 / See Also

- [`sigco3111/ai-gm`](https://github.com/sigco3111/ai-gm) — 공통 엔진 / shared engine
- (장르 1) [`sigco3111/ai-gm-strategy-war`](https://github.com/sigco3111/ai-gm-strategy-war) — 전략/전쟁
- (장르 2) [`sigco3111/ai-gm-fantasy-rpg`](https://github.com/sigco3111/ai-gm-fantasy-rpg) — 판타지 RPG
- (장르 3) [`sigco3111/ai-gm-sci-fi-explore`](https://github.com/sigco3111/ai-gm-sci-fi-explore) — SF 탐험
- [ai-gm-architecture.md](https://gist.github.com/sigco3111/) — 풀 디자인 문서 (한글) / full design doc (Korean)

## 📄 라이선스 / License

Apache 2.0 — see [LICENSE](LICENSE).
