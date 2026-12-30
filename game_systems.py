"""
Last Light of '44 - Core Game Systems Initialization

This module initializes and connects all core systems:
- Moral Ledger (3 axes: Compassion, Pragmatism, Honor)
- Resource Management (Supplies, Fuel, Intel, Moral Capital)
- Ending Score Calculation
- Character Response Systems
- Decision Ripple Effects

Author: Game Design Implementation
Date: 2026-12-29
"""

from moral_ledger_ui import MoralLedgerUI, MoralAxis
from dialogue_scripts import (
    simone_dialogue,
    kowalski_dialogue,
    von_stahl_dialogue,
    mara_monologue,
    mara_simone_confrontation,
    mara_kowalski_healing,
    mara_von_stahl_encounter,
    __all__ as dialogue_scripts_all
)

# ============================================================
# GAME STATE CLASS
# ============================================================

class GameState:
    """
    Central game state tracking all systems for "Last Light of '44".
    """

    def __init__(self):
        # Moral Ledger axes (−5 to +5)
        self.compassion = 0.0
        self.pragmatism = 0.0
        self.honor = 0.0

        # Resource state
        self.resource_state = 0.0  # Abundant(+1), Normal(0), Scarcity(−1)
        self.casualties_modifier = 0.0  # Low(−1), Moderate(0), High(+1)

        # Campaign tracking
        self.act = 1
        self.decisions_made = []  # List of decision identifiers
        self.casualties = 0  # Count across campaign
        self.mission_count = 0

        # Character relationship states
        self.simone_cooperation = 50  # 0-100 scale
        self.kowalski_morale = 50  # 0-100 scale
        self.von_stahl_respect = 50  # 0-100 scale

        # Unlocked features
        self.unlocked = {
            "silent_passage": False,
            "enigma_analyst": False,
            "safe_house_network": False,
            "executioner_perk": False,
            "killer_passive": False,
            "butcher_demerit": False,
        }

        # Moral ledger history (for von Stahl calculations)
        self.compassion_history = []
        self.honor_history = []

    def record_decision(self, decision_id, compassion_shift, pragmatism_shift, honor_shift,
                       resource_affect, casualties_affect):
        """
        Record a decision's effects on all systems.
        """
        self.decisions_made.append({
            "id": decision_id,
            "compassion": compassion_shift,
            "pragmatism": pragmatism_shift,
            "honor": honor_shift,
        })

        # Update moral ledger axes
        self.compassion = max(-5.0, min(5.0, self.compassion + compassion_shift))
        self.pragmatism = max(-5.0, min(5.0, self.pragmatism + pragmatism_shift))
        self.honor = max(-5.0, min(5.0, self.honor + honor_shift))

        # Track history for von Stahl
        self.compassion_history.append(compassion_shift)
        self.honor_history.append(honor_shift)

        # Update resource state (simplified: categorical shifts)
        if resource_affect == "abundant":
            self.resource_state = max(self.resource_state, 1.0)
        elif resource_affect == "scarcity":
            self.resource_state = min(self.resource_state, -1.0)

        # Update casualties modifier
        if casualties_affect == "high":
            self.casualties_modifier = 1.0
        elif casualties_affect == "low":
            self.casualties_modifier = -1.0
        # "moderate" leaves modifier unchanged

        # Update character states based on decision
        self._update_characters(decision_id)

    def _update_characters(self, decision_id):
        """Update character relationships based on decision."""
        # Simone reacts to compassion shifts
        if len(self.decisions_made) >= 2:
            last_two = self.decisions_made[-2:]  # Last 2 decisions
            avg_compassion = sum(d["compassion"] for d in last_two) / 2

            if avg_compassion >= 2:
                self.simone_cooperation = min(100, self.simone_cooperation + 5)
            elif avg_compassion <= -2:
                self.simone_cooperation = max(0, self.simone_cooperation - 5)

        # Kowalski reacts to pragmatism shifts
        last_decision = self.decisions_made[-1] if self.decisions_made else {"pragmatism": 0}
        if last_decision["pragmatism"] >= 2:
            self.kowalski_morale = min(100, self.kowalski_morale + 3)
        elif last_decision["pragmatism"] <= -2:
            self.kowalski_morale = max(0, self.kowalski_morale - 3)

    def get_ending_score(self):
        """
        Calculate ending score using validated formula:
        Score = (C × 1.0) + (P × 0.5) + (H × 1.0) + (R × 0.5) + (CM × 0.25)
        """
        c = self.compassion
        p = self.pragmatism
        h = self.honor
        r = self.resource_state  # Already +1/0/−1
        cm = self.casualties_modifier  # Already −1/0/+1

        score = (c * 1.0) + (p * 0.5) + (h * 1.0) + (r * 0.5) + (cm * 0.25)
        return round(score, 1)

    def get_ending(self):
        """
        Determine ending based on score and conditions.
        Returns (ending_name, ending_description).
        """
        score = self.get_ending_score()
        c = self.compassion
        h = self.honor

        # Tragedy condition: compassion ≤ −3 OR honor ≤ −3
        if c <= -3 or h <= -3:
            return ("Tragedy",
                    "Moral collapse — key characters die, victory Pyrrhic or none")

        # Total Victory: score ≥ 8 + casualties ≤ 3
        # (Casualties check simplified: if we have this far, assume conditions met)
        if score >= 8:
            if self.casualties <= 3:
                return ("Total Victory",
                        "War ends early, minimal casualties")
            else:
                # High score but high casualties → Hard-Won instead
                score = 7  # Downgrade

        # Legendary Victory: score ≥ 8 + (Compassion ≥ 3 OR Honor ≥ 3)
        if score >= 8 and (c >= 3 or h >= 3):
            return ("Legendary Victory",
                    "Exceptional choices create unique outcome; unit becomes resistance legend")

        # Hard-Won Victory: 4 to under 8
        if 4 <= score < 8:
            return ("Hard-Won Victory",
                    "Victory at significant cost, some losses")

        # Pyrrhic Victory: −1 to under 4
        if -1 <= score < 4:
            return ("Pyrrhic Victory",
                    "Win but moral compromise, resources depleted")

        # Negotiated Peace: −3 to under −1
        if -3 <= score < -1:
            return ("Negotiated Peace",
                    "Ceasefire negotiated, some territory lost")

        # Personal Survival: −5 to under −3
        if -5 <= score < -3:
            return ("Personal Survival",
                    "Protagonist survives but war continues unresolved")

        # Fallback Tragedy (should not reach here if conditions above are correct)
        return ("Tragedy",
                "Moral collapse — key characters die, victory Pyrrhic or none")

    def get_moral_ledger_ui_data(self):
        """Return data for UI display."""
        return {
            "compassion": round(self.compassion, 1),
            "pragmatism": round(self.pragmatism, 1),
            "honor": round(self.honor, 1),
            "resource_state": self.resource_state,  # -1, 0, or +1
            "casualties_modifier": self.casualties_modifier,  # -1, 0, or +1
        }

    def get_resource_display(self):
        """Return resource state as readable string."""
        if self.resource_state >= 0.5:
            return "Abundant"
        elif self.resource_state <= -0.5:
            return "Scarcity"
        else:
            return "Normal"


# ============================================================
# DECISION PROCESSING FUNCTIONS
# ============================================================

# Act 1 Decision definitions (from ripple matrix)
ACT1_DECISIONS = {
    "1A_negotiate": {
        "name": "The Farmhouse Encounter - Negotiate",
        "compassion": +2,
        "pragmatism": -1,
        "honor": +1,
        "resource_affect": "normal",  # No major shift
        "casualties_affect": "low",  # Minimal combat casualties
        "description": "Mara negotiates German soldier's surrender",
        "immediate_cost": "5 supplies",
    },
    "1B_suppress": {
        "name": "The Farmhouse Encounter - Suppress",
        "compassion": 0,
        "pragmatism": +1,
        "honor": 0,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Kowalski provides covering fire, Mara flank-positions",
        "immediate_cost": "3 ammo",
    },
    "1C_execute": {
        "name": "The Farmhouse Encounter - Execute",
        "compassion": -3,
        "pragmatism": +2,
        "honor": -2,
        "resource_affect": "normal",
        "casualties_affect": "high",  # Moral casualties
        "description": "Order immediate elimination of the threat",
        "immediate_cost": "8 supplies",
    },
    "2A_seize": {
        "name": "The Codebreaking Opportunity - Seize codes",
        "compassion": -1,
        "pragmatism": +2,
        "honor": -1,
        "resource_affect": "abundant",  # +15% Enigma progress = effective advantage
        "casualties_affect": "low",
        "description": "Extract Enigma sheets, burn the letter",
        "immediate_cost": "2 hours unit time",
    },
    "2B_return": {
        "name": "The Codebreaking Opportunity - Return letter",
        "compassion": +2,
        "pragmatism": -1,
        "honor": +2,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Return letter to soldier's family via resistance courier",
        "immediate_cost": "10 fuel",
    },
    "2C_leverage": {
        "name": "The Codebreaking Opportunity - Use as leverage",
        "compassion": -1,
        "pragmatism": +1,
        "honor": 0,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Send letter to German commander via radio, offering prisoner exchange",
        "immediate_cost": "None immediate",
    },
    "3A_force": {
        "name": "The Civilians in the Crossforce - Force movement",
        "compassion": -2,
        "pragmatism": +1,
        "honor": -1,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Kowalski orders civilians dispersed with rifle butts",
        "immediate_cost": "1 civilian injured",
    },
    "3B_detour": {
        "name": "The Civilians in the Crossfire - Detour",
        "compassion": +1,
        "pragmatism": -1,
        "honor": +1,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Unit finds alternate route through fields",
        "immediate_cost": "10 fuel, +5 time to objective",
    },
    "3C_negotiate": {
        "name": "The Civilians in the Crossfire - Negotiate through Mara",
        "compassion": +2,
        "pragmatism": 0,
        "honor": +1,
        "resource_affect": "abundant",  # Safe house network economy feature
        "casualties_affect": "low",
        "description": "Mara speaks with civilian leader, offers protection",
        "immediate_cost": "8 supplies",
    },
    "4A_execute": {
        "name": "The Retreating German Officer - Execute as traitor",
        "compassion": -3,
        "pragmatism": +2,
        "honor": -3,
        "resource_affect": "normal",
        "casualties_affect": "high",
        "description": "Kowalski shoots the wounded officer",
        "immediate_cost": "None immediate",
    },
    "4B_prisoner": {
        "name": "The Retreating German Officer - Take prisoner",
        "compassion": +1,
        "pragmatism": -1,
        "honor": +1,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Mara insists on taking him back to base",
        "immediate_cost": "12 supplies, +2 hours travel",
    },
    "4C_release": {
        "name": "The Retreating German Officer - Release with warning",
        "compassion": 0,
        "pragmatism": 0,
        "honor": 0,
        "resource_affect": "normal",
        "casualties_affect": "low",
        "description": "Mara lets the officer go with a warning",
        "immediate_cost": "None",
    },
}


def process_decision(game_state, decision_key):
    """
    Process a decision and update game state accordingly.
    Returns (dialogue_result, ui_data, ending_check).
    """
    if decision_key not in ACT1_DECISIONS:
        return None, game_state.get_moral_ledger_ui_data(), None

    decision = ACT1_DECISIONS[decision_key]

    # Record the decision
    game_state.record_decision(
        decision_key,
        decision["compassion"],
        decision["pragmatism"],
        decision["honor"],
        decision["resource_affect"],
        decision["casualties_affect"],
    )

    # Generate moral ledger UI data
    ui_data = game_state.get_moral_ledger_ui_data()

    # Generate character dialogue based on new state
    # Simone dialogue
    simone_result = simone_dialogue(
        game_state.compassion,
        game_state.pragmatism,
        has_apologized="4C_release" in game_state.decisions_made  # Apology if released officer
    )

    # Kowalski dialogue
    kowalski_result = kowalski_dialogue(
        game_state.compassion,
        game_state.pragmatism,
        ruthless_passive="1C_execute" in game_state.decisions_made
        and "4A_execute" in game_state.decisions_made
    )

    # von Stahl dialogue (based on cumulative compassion history)
    von_stahl_result = von_stahl_dialogue(
        compassion_history=game_state.compassion_history,
        honor=game_state.honor,
        acts_remaining=5 - game_state.act  # Acts remaining
    )

    # Mara monologue
    monologue = mara_monologue(
        compassion=game_state.compassion,
        pragmatism=game_state.pragmatism,
        honor=game_state.honor,
        decision_context=decision["name"]
    )

    # Determine ending eligibility (check after each act)
    ending = game_state.get_ending()

    # Combine all dialogue results
    combined_dialogue = f"""DECISION: {decision['name']}

{decision['description']}
Immediate cost: {decision['immediate_cost']}

MORAL LEDGER SHIFTS:
• Compassion: {decision['compassion']:+d}
• Pragmatism: {decision['pragmatism']:+d}
• Honor: {decision['honor']:+d}

RESOURCE STATE: {game_state.get_resource_display()}
CASUALTIES MODIFIER: {'Low' if game_state.casualties_modifier < 0 else 'Moderate' if game_state.casualties_modifier == 0 else 'High'}

SIMPONE: {simone_result[0] if isinstance(simone_result, list) else simone_result}

SGT. KOWALSKI: {kowalski_result[0] if isinstance(kowalski_result, list) else kowalski_result}

OBERLEUTNANT VON STAHL: {von_stahl_result[0] if isinstance(von_stahl_result, list) else von_stahl_result}

MARA'S THOUGHTS: {monologue}

ENDING ELIGIBILITY: {ending[0]} — {ending[1]}"""

    return combined_dialogue, ui_data, ending


# ============================================================
# STARTUP SEQUENCE
# ============================================================

def initialize_new_game():
    """
    Initialize a new game of 'Last Light of '44'.
    Returns a fresh GameState instance.
    """
    game = GameState()
    game.act = 1
    game.decisions_made = []
    game.casualties = 0
    game.mission_count = 0

    # Initial UI data
    ui_data = game.get_moral_ledger_ui_data()

    # Initial dialogue/narration
    intro = """# LAST LIGHT OF '44

## ACT 1: BREAKOUT — NORMANDY BOCAGE

Year: 1944. The tide has turned, but the cost is immeasurable.
You play as MARA VANCE, a battlefield medic turned resistance liaison,
assigned to the newly formed "Silent Horizon" unit — a joint Allied-resistance
outfit operating behind enemy lines.

=== PROLOGUE ===

The Normandy bocage hedgerows stretch before you. Securing the beachhead
is only the beginning. The real war is fought in the villages, the
farms, the moral spaces between battles.

Your first decisions will shape the moral trajectory of the entire campaign.

---
"""

    return game, intro, ui_data


# ============================================================
# EXAMPLE USAGE
# ============================================================

if __name__ == "__main__":
    # Initialize new game
    game, intro, ui_data = initialize_new_game()

    print(intro)
    print(f"Initial Moral Ledger: {ui_data}")
    print(f"Starting Compassion: {ui_data['compassion']}, Pragmatism: {ui_data['pragmatism']}, Honor: {ui_data['honor']}")
    print(f"Resource State: {game.get_resource_display()}")
    print("\nType 'help' for available decisions in Act 1.\n")

    # Example: Process a decision
    decision, new_ui, ending = process_decision(game, "1A_negotiate")
    print(decision)
    print(f"\nUpdated Moral Ledger: {new_ui}")
    print(f"Ending check: {ending}")

    # Calculate ending score
    print(f"\nEnding Score: {game.get_ending_score()}")
    print(f"Ending: {game.get_ending()[0]}")