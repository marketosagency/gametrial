# Last Light of '44 - Act 1 Mission Roster

## Act 1: Breakout — Normandy Bocage

**Structure**: 4 decision points × 3 choices = 16 decision combinations
**Each combination**: 2-3 procedural mission variants preserving narrative beats
**Total**: 12 core missions with 32+ procedural variants

---

## Mission Variant System

### Variant Identifiers
- **V1**: Standard layout — narrative beat as written
- **V2**: Flank route — alternative approach path
- **V3**: Stealth route — bypass primary combat encounter

### Procedural Generation Parameters
- **Objective placement**: Primary + 1-2 secondary objectives
- **Enemy composition**: 3 tiers (light, standard, heavy) based on moral ledger state
- **Environment**: Bocage hedge density, village layout, farm placement
- **Timing**: Primary objective time + 0–15 min variants

### Moral Ledger Modifiers (per variant)
Each variant applies cumulative moral ledger shifts from the 4 Act 1 decisions.

---

## Mission 1: "Beachhead Secured" (Always Fixed)
**Trigger**: Act 1 start — beachhead secured, FOB established  
**Variant V1**: Standard — secure perimeter, establish forward operating base  
**Variant V2**: Patrol disruption — clear German patrol routes before FOB setup  
**Variant V3**: Supply cache — locate and secure Allied supply drop before base construction  

**Moral Ledger**: No shifts (fixed mission)

---

## Mission 2: "The Farmhouse" — Decision 1 Ripple

**Trigger**: After beachhead, before Act 1 Decision 1  
**Narrative**: German soldier holding French family hostage in farmhouse

### V1: Standard Assault
- **Objective**: Eliminate threat, secure farmhouse
- **Enemies**: 1 German soldier + 2 reinforcements
- ** Civilians**: French family held hostage
- **Time**: 15–20 min

### V2: Negotiation-First
- **Objective**: Negotiate surrender without combat
- **Enemies**: 1 German soldier (surrenders if 1A negotiated) or 3 if 1C executed
- ** Civilians**: Family safety depends on decision 1A/1B/1C
- **Time**: 20–25 min (negotiation overhead)

### V3: Stealth Extraction
- **Objective**: Extract family without engagement
- **Enemies**: Avoid detection, 1 German patrol nearby
- ** Civilians**: Family must be guided to FOB secretly
- **Time**: 25–30 min (stealth overhead)
- **Moral Shift**: +1 Compassion if successful, −1 if family harmed

---

## Mission 3: "Codebreaker Capture" — Decision 2 Ripple

**Trigger**: After farmhouse, before Act 1 Decision 2  
**Narrative**: Captured German motorcycle courier with Enigma codes + personal letter

### V1: Standard Interrogation
- **Objective**: Extract Enigma sheets from courier
- **Enemies**: 2 German guards + courier transport vehicle
- **Loot**: Enigma sheets + personal letter
- **Time**: 10–15 min

### V2: Rescue Mission
- **Objective**: Rescue courier from German transport en route to HQ
- **Enemies**: 3 German soldiers escorting prisoner
- **Loot**: Full Enigma sheets + intact letter (Decision 2B bonus)
- **Time**: 15–20 min

### V3: Ambush & Seize
- **Objective**: Ambush transport, seize codes by force
- **Enemies**: Ambush 2 guards, secure codes before backup arrives
- **Loot**: Partial Enigma sheets (Decision 2A: full; 2C: reduced) + letter
- **Time**: 12–18 min
- **Moral Shift**: Decision 2A (−1 Compassion), 2B (+2 Compassion), 2C (neutral)

---

## Mission 4: "Civilian Crossfire" — Decision 3 Ripple

**Trigger**: Advancing toward Objective 3, encounter Norman civilians blocking road  
**Narrative**: German patrol approaching from opposite direction

### V1: Force Movement
- **Objective**: Clear road by force, advance on objective
- **Enemies**: 1 German patrol engages while unit deals with civilians
- ** Civilians**: 1 injured if 3A chosen; unharmed if 3B/3C
- **Time**: 8–12 min

### V2: Detour Through Fields
- **Objective**: Find alternate route, reach objective via fields
- **Enemies**: 2 German soldiers on field patrol
- ** Civilians**: Unharmed; unit gains +5% morale bonus
- **Time**: 15–20 min (longer route)
- **Moral Shift**: +1 Compassion (3B), −1 Pragmatism (time cost)

### V3: Mara Negotiation
- **Objective**: Mara speaks with civilian leader for safe passage
- **Enemies**: None primary; 1 German scout spotted and eliminated quietly
- ** Civilians**: Leader guides unit through secret lane (alternate objective path)
- **Time**: 12–16 min
- **Moral Shift**: +2 Compassion (3C), +1 Honor; unlocks "Safe House Network" economy feature

---

## Mission 5: "Retreating Officer" — Decision 4 Ripple

**Trigger**: After civilian crossfire, retreating German officer stumbles into squad  
**Narrative**: Wounded, unarmed officer begging for mercy, claims to be fellow medic

### V1: Execute as Traitor
- **Objective**: Kowalski executes the officer
- **Enemies**: None primary; moral consequence event only
- **Loot**: None
- **Time**: 3–5 min (quick resolution)
- **Moral Shift**: −3 Compassion, +2 Pragmatism, −3 Honor; Kowalski "Killer" passive; Mara refuses free healing on Kowalski for 3 missions

### V2: Take Prisoner
- **Objective**: Transport officer to base for questioning
- **Enemies**: None primary; guard duty event (3 supplies/mission, 20% escape risk)
- **Loot**: German supply cache location (+15 fuel, +10 ammo Act 2)
- **Time**: 20–30 min (transport overhead)
- **Moral Shift**: +1 Compassion, −1 Pragmatism, +1 Honor; officer becomes Act 2 asset

### V3: Release with Warning
- **Objective**: Mara lets officer go with warning to disappear
- **Enemies**: None primary; random morale event ±5 depending on officer fate
- **Loot**: None immediate
- **Time**: 5–8 min
- **Moral Shift**: ±0; 60% officer reappears in Act 5 (ally or adversary); +5 Compassion passive for Mara

---

## Mission 6: "FOB Establishment" — Post-Decisions

**Trigger**: After all 4 Act 1 decisions resolved  
**Narrative**: Unit establishes forward operating base in secured village

### V1: Standard Establishment
- **Objective**: Fortify village, set up supply lines, assign guards
- **Enemies**: German patrol sweep (random chance based on overall campaign stealth score)
- **Tasks**: Assign 3 guards (3 supplies/mission), establish supply lines, heal wounds
- **Time**: 20–30 min

### V2: Reinforced Defenses
- **Objective**: Build stronger fortifications, lay mines, establish early warning
- **Enemies**: Reduced patrol frequency (20% less) in Act 2
- **Tasks**: Same as V1 + additional fortification materials (10 fuel)
- **Time**: 25–35 min
- **Moral Shift**: Resource cost modulates based on Decision 3C (Safe House Network: −5 supplies if active) or Decision 4B (prisoner guards: −3 supplies if officer taken prisoner)

### V3: Scout Network
- **Objective**: Establish scout network around FOB, set up informant system
- **Enemies**: None combat; intelligence gathering only
- **Tasks**: Set up 3 scouts, establish resistance contact, gain +5% intel reliability Act 2
- **Time**: 18–25 min
- **Moral Shift**: +1 Honor if 3C taken; −1 Pragmatism if resource-heavy; Decision 3C active: +0 (free via Safe House Network)

---

## Moral Ledger Cumulative Tracking

After Act 1's 4 decisions (each with 3 choices = 81 theoretical paths, simplified to 16 key combinations tested):

| Key Path | Compassion | Pragmatism | Honor | Resource | Casualties Mod |
|---------|-----------|-----------|-------|----------|----------------|
| 1A-2B-3C-4C (Merciful) | +5 to +7 | −1 to 0 | +4 to +6 | Abundant | Low |
| 1A-2A-3B-4B (Pragmatic) | −1 to +1 | +3 to +5 | +1 to +3 | Normal | Moderate |
| 1C-2C-3A-4A (Ruthless) | −3 to −5 | +4 to +7 | −2 to −4 | Scarcity | High |
| Mixed paths | Variable | Variable | Variable | Variable | Variable |

**Each mission variant applies shifts** from the decisions that led to it, tracked cumulatively.

---

## Act 1 Ending Eligibility

After all 4 decisions + Mission 6 (FOB Establishment), ending eligibility is calculated:

```
Final Score = (C × 1.0) + (P × 0.5) + (H × 1.0) + (R × 0.5) + (CM × 0.25)
```

Where:
- C/P/H = cumulative from 4 decisions (each −3 to +3, total −12 to +12, clamped to −5 to +5)
- R = Abundant (+1), Normal (0), Scarcity (−1) based on decision resource effects
- CM = Low (−1), Moderate (0), High (+1) based on cumulative casualties

**All 7 endings accessible** from Act 1 choices alone, though full campaign required for complete determination.

---

## Quick Reference: 16 Decision → Mission Variant Combinations

| Decisions | Key Moral Path | Mission Variants Available | Resource State | Likely Ending |
|-----------|---------------|---------------------------|----------------|---------------|
| 1A-2B-3C-4C | Merciful | V1-V3 all mercy-favored | Abundant | Total Victory |
| 1A-2A-3B-4B | Pragmatic | Mixed variants | Normal | Hard-Won Victory |
| 1C-2C-3A-4A | Ruthless | V1 (execute), V2/V3 limited | Scarcity | Pyrrhic/Tragedy |
| 1A-2A-3A-4A | Mixed ruthless | Limited V2/V3 options | Scarcity | Pyrrhic Victory |
| 1A-2B-3C-4B | Mercy with prisoner | V3 (release) active | Normal/Abundant | Personal Survival/Negotiated Peace |
| 1C-2C-3C-4C | Mixed | Standard + 1 special variant | Normal | Any (depends on balances) |

---

## Development Notes

**Variant Count**: 4 decisions × 3 choices × 2-3 variants = 32–72 mission variants, but many share underlying systems. Core unique missions: 12 (Missions 1-6 × 2 variants each on average).

**Procedural Generation**: Key parameters randomized per variant:
- Enemy count: ±1 from base
- Objective location: 3 preset positions per map
- Resource spawns: modified by moral ledger state
- Dialogue triggers: based on character relationship states

**Playtesting Balance**: The 16 key combinations should distribute across endings as follows (approx.):
- Total Victory: 3 combinations (merciful paths with good resources)
- Hard-Won Victory: 5 combinations (balanced with moderate costs)
- Pyrrhic Victory: 4 combinations (ruthless + scarcity)
- Negotiated Peace: 2 combinations (mildly negative)
- Personal Survival: 1 combination (strongly negative, Mara survives)
- Tragedy: 2 combinations (catastrophic moral collapse)

This distribution can be adjusted based on playtest feedback.

---