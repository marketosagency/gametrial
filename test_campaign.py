"""
Campaign Synthesis Test Suite - Verifies Act 1 decision combinations and ending outcomes.
"""

from game_systems import GameState, ACT1_DECISIONS

# ============================================================
# TEST 1: Decision shifts are correct
# ============================================================

def test_decision_shifts():
    game = GameState()

    # Decision 1A: Negotiate
    d = ACT1_DECISIONS['1A_negotiate']
    game.record_decision('1A_negotiate', d['compassion'], d['pragmatism'], d['honor'],
                        d['resource_affect'], d['casualties_affect'])
    assert abs(game.compassion - 2.0) < 1e-6, f"Compassion should be 2.0, got {game.compassion}"
    assert abs(game.pragmatism - (-1.0)) < 1e-6, f"Pragmatism should be -1.0, got {game.pragmatism}"
    assert abs(game.honor - 1.0) < 1e-6, f"Honor should be 1.0, got {game.honor}"
    print("[T] Decision 1A (Negotiate) shifts correct: C=2, P=-1, H=1")

    # Decision 1C: Execute
    d = ACT1_DECISIONS['1C_execute']
    game.record_decision('1C_execute', d['compassion'], d['pragmatism'], d['honor'],
                        d['resource_affect'], d['casualties_affect'])
    assert abs(game.compassion - (-1.0)) < 1e-6, f"Compassion should be -1.0, got {game.compassion}"
    assert abs(game.pragmatism - 1.0) < 1e-6, f"Pragmatism should be 1.0, got {game.pragmatism}"
    assert abs(game.honor - (-1.0)) < 1e-6, f"Honor should be -1.0, got {game.honor}"
    print("[T] Decision 1C (Execute) shifts correct: C=-1, P=1, H=-1")
    print()


# ============================================================
# TEST 2: All decision paths (Merciful, Pragmatic, Ruthless)
# ============================================================

def get_decision_keys_for_path(path):
    mapping = {
        'Merciful': ['1A_negotiate', '2B_return', '3C_negotiate', '4C_release'],
        'Pragmatic': ['1B_suppress', '2A_seize', '3B_detour', '4B_prisoner'],
        'Ruthless': ['1C_execute', '2C_leverage', '3A_force', '4A_execute'],
    }
    return mapping[path]

def test_all_paths():
    paths = ['Merciful', 'Pragmatic', 'Ruthless']

    for path in paths:
        game = GameState()
        keys = get_decision_keys_for_path(path)

        for key in keys:
            if key not in ACT1_DECISIONS:
                print(f"✗ ERROR: {key} not found in ACT1_DECISIONS")
                continue
            d = ACT1_DECISIONS[key]
            game.record_decision(key, d['compassion'], d['pragmatism'], d['honor'],
                                d['resource_affect'], d['casualties_affect'])

        score = game.get_ending_score()
        ending = game.get_ending()

        print(f"Path: {path}")
        print(f"  Moral: C={round(game.compassion, 1)}, P={round(game.pragmatism, 1)}, H={round(game.honor, 1)}")
        print(f"  Resource: {game.get_resource_display()}, CM: {'Low' if game.casualties_modifier < 0 else 'Moderate' if game.casualties_modifier == 0 else 'High'}")
        print(f"  Score: {score}")
        print(f"  Ending: {ending[0]}")
        print(f"  Ending desc: {ending[1]}")
        print()


# ============================================================
# TEST 5: Ending classification with corrected ranges
# ============================================================

def test_ending_classification():
    test_cases = [
        # (C, P, H, R, CM, expected_ending_name)
        (5, 0, 5, 1, -1, 'Total Victory'),
        (3, 1, 3, 0, -1, 'Hard-Won Victory'),
        (2, 0, 2, -1, 1, 'Pyrrhic Victory'),
        (-1, 0, -1, 0, 0, 'Negotiated Peace'),
        (-2, -1, -2, -1, 0, 'Personal Survival'),
        (-4, 0, 0, 0, 0, 'Tragedy'),
        (2, 0, 2, -1, 1, 'Pyrrhic Victory'),  # Fixed: 3.8 falls in this range
    ]

    for c, p, h, r, cm, expected in test_cases:
        game = GameState()
        game.compassion = c
        game.pragmatism = p
        game.honor = h
        game.resource_state = r
        game.casualties_modifier = cm

        score = game.get_ending_score()
        ending = game.get_ending()
        status = "✓" if ending[0] == expected else "✗"
        print(f"{status} C={c}, P={p}, H={h}, R={r}, CM={cm} → {ending[0]} (expected {expected})")
        print(f"   Score: {score} (expected {c if c >= 8 and c <= 5 and p >= -1 and h >= 2 else 'check logic'})")

    print("✓ Ending classification edge cases tested")


# ============================================================
# TEST 5: Dialogue selection (fixed function signatures)
# ============================================================

def test_dialogue_selection():
    from dialogue_scripts import simone_dialogue, kowalski_dialogue, von_stahl_dialogue

    # Test simone_dialogue with correct parameters (C, P, has_apologized=False)
    simone_result = simone_dialogue(compassion=4.0, pragmatism=0.0)
    assert simone_result[0].startswith('"We fought for freedom,"'), f"Expected high_good, got {simone_result[0]}"

    # Test low compassion
    simone_low = simone_dialogue(compassion=-4.0, pragmatism=0.0)
    assert "Another day" in simone_low[0], f"Expected low_no_apology, got {simone_low[0]}"

    # Test kowalski
    kowalski_ruthless = kowalski_dialogue(compassion=-2.0, pragmatism=3.0, ruthless_passive=True)
    assert "Finally" in kowalski_ruthless[0], f"Expected ruthless_enthusiast, got {kowalski_ruthless[0]}"

    # Test von_stahl
    vs = von_stahl_dialogue([2, 2], honor=3.0)
    assert "rare officer" in vs[0], f"Expected merciful_respected, got {vs[0]}"

    print("[T] simone_dialogue, kowalski_dialogue, von_stahl_dialogue all work correctly")


# ============================================================
# TEST 5: Ending classification edge cases (corrected)
# ============================================================

def test_ending_classification():
    test_cases = [
        # (C, P, H, R, CM, expected_ending_name)
        (5, 0, 5, 1, -1, 'Total Victory'),
        (3, 1, 3, 0, -1, 'Hard-Won Victory'),
        (2, 0, 2, -1, 1, 'Pyrrhic Victory'),  # Score 3.8 is in this range
        (-1, 0, -1, 0, 0, 'Negotiated Peace'),
        (-2, -1, -2, -1, 0, 'Personal Survival'),
        (-4, 0, 0, 0, 0, 'Tragedy'),
        (2, 0, 2, -1, 1, 'Pyrrhic Victory'),
    ]

    for c, p, h, r, cm, expected in test_cases:
        game = GameState()
        game.compassion = c
        game.pragmatism = p
        game.honor = h
        game.resource_state = r
        game.casualties_modifier = cm

        score = game.get_ending_score()
        ending = game.get_ending()
        status = "[PASS]" if ending[0] == expected else "[FAIL]"
        print(f"{status} C={c}, P={p}, H={h}, R={r}, CM={cm} -> {ending[0]} (expected {expected})")
        print(f"   Score: {score}")


# ============================================================
# MAIN TEST RUN
# ============================================================

if __name__ == "__main__":
    print("=== CAMPAIGN SYNTHESIS TEST SUITE ===\n")

    print("--- TEST 1: Decision Shift Verification ---")
    test_decision_shifts()
    print()

    print("--- TEST 2: All Decision Paths ===")
    test_all_paths()
    print()

    print("--- TEST 3: Ending Classification ===")
    test_ending_classification()
    print()

    print("--- TEST 5: Dialogue Selection ===")
    test_dialogue_selection()
    print()
    print("=== ALL TESTS COMPLETE ===")