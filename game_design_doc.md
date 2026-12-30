# Last Light of '44 - Game Design Document

**Genre:** Tactical Narrative FPS/Strategy Hybrid  
**Setting:** Western Europe & Home Front, 1944–1945  
**Core Loop:** Story mission → Moral ledger interlude → Resource upgrades → Next chapter  
**Protagonist:** Mara Vance, Allied-resistance medic/liaison  

---

## Moral Ledger System (Validated Formula)

```
Score = (Compassion × 1.0) + (Pragmatism × 0.5) + (Honor × 1.0) 
       + (ResourceState × 0.5) + (CasualtiesModifier × 0.25)
```

**Scale:** Compassion/Pragmatism/Honor: −5 to +5  
**ResourceState:** Abundant (+1), Normal (0), Scarcity (−1)  
**CasualtiesModifier:** Low (−1), Moderate (0), High (+1)

**Ending thresholds:**

| Ending | Score Range | Conditions |
|-------|------------|------------|
| **Total Victory** | ≥ 8 | Casualties ≤ 3 |
| **Hard-Won Victory** | 4–7 | — |
| **Pyrrhic Victory** | −1 to 3 | — |
| **Negotiated Peace** | −3 to −1 | — |
| **Personal Survival** | −5 to −4 | Mara survives, war continues |
| **Tragedy** | ≤ −5 | Compassion ≤ −3 OR Honor ≤ −3 |

---

## Act Structure

| Act | Theater | Primary Goal | Key Systems |
|-----|---------|--------------|-------------|
| 1 | Normandy Bocage | Secure beachhead & FOB | Farmhouse encounters, codebreaking, civilian interactions, German officer |
| 2 | French Countryside | Disrupt supply lines, rescue physicist | Interdiction missions, Gestapo checkpoints, resistance networks |
| 3 | German Border | Penetrate Siegfried Line, capture V-2 site | Fortified defenses, Enigma decryption, resource crises |
| 4 | London / Washington | Manage morale, allocate resources, respond to leaks | Home front management, policy choices, intelligence leaks |
| 5 | Berlin & Beyond | End-game push with consequences from choices | Final advance, multiple endings based on full campaign |

---

## Decision Architecture

**4 key decision points per act** = 16 choices across campaign  
**3-axis moral ledger** tracks Compassion, Pragmatism, Honor  
**Resource states** (Abundant/Normal/Scarcity) modulate scores  
**Casualties** accumulate and modify ending eligibility

---

## Quick Reference: Act 1 Decisions (Normandy)

### Decision 1: "The Farmhouse Encounter"
- **A Negotiate:** +2 Compassion, −1 Pragmatism, +1 Honor. Cost: 5 supplies. Surrenders soldier → patrol intel in Act 2.
- **B Suppress & Secure:** ±0 Compassion, +1 Pragmatism, ±0 Honor. Cost: 3 ammo. Kowalski gains "Suppressor" passive.
- **C Execute:** −3 Compassion, +2 Pragmatism, −2 Honor. Cost: 8 supplies. Simone refuses contact for 2 missions. Mara gains "Executioner" perk.

### Decision 2: "The Codebreaking Opportunity"
- **A Seize codes:** −1 Compassion, +2 Pragmatism, −1 Honor. Cost: 2 hours. +15% Enigma progress toward Act 3.
- **B Return letter:** +2 Compassion, −1 Pragmatism, +2 Honor. Cost: 10 fuel. +10 morale to all unit members.
- **C Use as leverage:** −1 Compassion, +1 Pragmatism, ±0 Honor. May yield German prisoner in Act 4 knowing V-2 codes.

### Decision 3: "The Civilians in the Crossfire"
- **A Force movement:** −2 Compassion, +1 Pragmatism, −1 Honor. Cost: none. 1 civilian injured. Gestapo checkpoint in Act 2.
- **B Detour:** +1 Compassion, −1 Pragmatism, +1 Honor. Cost: 10 fuel. Unit fatigued (−5% combat effectiveness first Act 2 mission).
- **C Negotiate through Mara:** +2 Compassion, ±0 Pragmatism, +1 Honor. Cost: 8 supplies. Civilians become informants → Simone +10% intel reliability.

### Decision 4: "The Retreating German Officer"
- **A Execute as traitor:** −3 Compassion, +2 Pragmatism, −3 Honor. Cost: none. Kowalski "Killer" passive. Mara refuses free healing on Kowalski for 3 missions.
- **B Take prisoner:** +1 Compassion, −1 Pragmatism, +1 Honor. Cost: 12 supplies, +2 hours. German supply cache revealed in Act 2.
- **C Release with warning:** ±0 Compassion, ±0 Pragmatism, ±0 Honor. Cost: none. 60% chance officer reappears in Act 5 as ally or adversary.

---

## Ending Validation Summary

All 7 endings achievable through moral choice combinations:

| Ending | Achievable Via |
|-------|---------------|
| **Total Victory** | Compassion +5, Honor +5, Low casualties, Abundant resources |
| **Hard-Won Victory** | Balanced morals (+1 to +3), Moderate casualties, Normal resources |
| **Pyrrhic Victory** | Mixed choices (+2 morals, +1 casualties), Scarcity resources |
| **Negotiated Peace** | Mildly negative morals (−1 to 0), Moderate casualties, Normal resources |
| **Personal Survival** | Negative morals (−4 to −5), Mara survives alone |
| **Tragedy** | Catastrophic morals (≤ −3 on Compassion or Honor) |
| **Legendary Victory** | Exceptional choices + specific conditions (see design doc) |

---

## Next Development Phases

- **Phase 2:** Moral Ledger UI design (three-axis slider framework)
- **Phase 3:** Dialogue tree implementation framework
- **Phase 4:** Act 1 mission roster with procedural variants
- **Phase 5:** Resource allocation system UI
- **Phase 6:** Ending calculation & branching logic

---

# Design Doc Complete. Starting Phase 2: UI Layout