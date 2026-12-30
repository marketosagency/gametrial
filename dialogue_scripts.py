"""
Last Light of '44 - Dialogue Scripts for Character Responses

Key character confrontations that bring the moral ledger to life.
Each script reflects how character responses vary based on player choices.
"""

# ============================================================
# SIMPONE (French Resistance) DIALOGUE
# ============================================================

def simone_dialogue(compassion, pragmatism, has_apologized=False):
    """
    Simone's response depends on moral ledger state and whether
    Mara has apologized for ruthless choices.
    """
    lines = {
        # High compassion, high honor path
        "high_good": [
            '"We fought for freedom," Simone says, her face lighting up. '
            '"And you? You remember what it means."',
            '+5 Resistance sentiment. Simone offers +5% intel reliability.',
            'Safe House Network unlocked.'
        ],
        # Medium compassion path (default)
        "medium": [
            '"You make the choices necessary to win," Simone says, her tone even. '
            '"But do not forget what we are fighting for."',
            '+2 Resistance sentiment.',
            'Standard intel reliability.'
        ],
        # Low compassion (ruthless path), no apology
        "low_no_apology": [
            '"Another day, another body," Simone says, her voice hardens. '
            '"How many must die for your precious victory?"',
            '-10 Resistance sentiment. Simone refuses team-up.',
            '[QUEST UNLOCKED] "Atonement": Save French civilian in Act 2 Mission 2'
        ],
        # Low compassion, with apology
        "low_with_apology": [
            '"I am sorry, Simone," Mara says, her voice genuine.',
            '"An apology does not bring them back," Simone replies.',
            '"I know. But I must live with my choices."',
            '"And I must live with you," Simone acknowledges. '
            '"I will work with you. But the moral ledger is noted."',
            '"Understood, Simone. I will not forget."'
        ],
        # Pragmatic path
        "pragmatic": [
            '"Efficiency has its place," Simone acknowledges. '
            '"But feeling should not blind us to the mission."',
            '+1 Efficiency sentiment. Neutral stance.',
            'Standard outcomes.'
        ]
    }

    # Determine which set based on compassion level
    c = compassion
    if c >= 3:
        return lines["high_good"]
    elif c <= -3 and not has_apologized:
        return lines["low_no_apology"]
    elif c <= -3 and has_apologized:
        return lines["low_with_apology"]
    elif -1 <= c <= 2:
        return lines["medium"]
    else:
        return lines["pragmatic"]


# ============================================================
# SGT. KOWALSKI DIALOGUE
# ============================================================

def kowalski_dialogue(compassion, pragmatism, ruthless_passive=False):
    """
    Sgt. Kowalski's response depends on moral ledger and
    whether he has ruthless passives active.
    """
    lines = {
        "high_compassion": [
            '"Sir, I don\'t like it either, but shooting prisoners..." '
            'Kowalski shakes his head. "It changes something in a man."',
            '+1 Honorable (rare for him). Unit morale +5.',
            'Kowalski more reluctant to execute future orders.'
        ],
        "pragmatic_loyal": [
            '"Command wants results. We get results, we go home sooner. '
            'That\'s the only math that matters," Kowalski says firmly.',
            '+1 Pragmatic. Kowalski fully committed to mission success.',
            'No morale penalty for ruthless choices.'
        ],
        "ruthless_enthusiast": [
            '"Finally. Someone who understands the reality of this war." '
            'Kowalski grins. "Let\'s finish the job."',
            '+1 Ruthless. Kowalski becomes more aggressive in combat.',
            'Kowalski "Killer" passive active: enemy suppression 20% less effective.'
        ],
        "butcher_demerit": [
            '"Death is already everywhere. One more or less doesn\'t '
            'change the outcome. Move out."',
            '-5 Unit morale. "Butcher" demerit active.',
            'Enemy troops 10% more likely to fight to the death.',
            'German aggression increased across campaign.'
        ]
    }

    c = compassion
    p = pragmatism

    # Determine path
    if ruthless_passive:
        return lines["ruthless_enthusiast"]
    elif c <= -3:
        return lines["butcher_demerit"]
    elif p >= 4 and c >= 0:
        return lines["pragmatic_loyal"]
    elif c >= 3:
        return lines["high_compassion"]
    else:
        return lines["pragmatic_loyal"]


# ============================================================
# OBERLEUTNANT VON STAHL DIALOGUE
# ============================================================

def von_stahl_dialogue(compassion_history, honor, acts_remaining=3):
    """
    German commander Oberleutnant von Stahl's reaction depends on
    how Mara has treated German prisoners/enemies throughout the campaign.
    """
    lines = {
        "merciful_respected": [
            '"A rare officer who respects the rules of war," '
            'von Stahl says, lowering his voice. "I will hesitate to '
            'order my men against you. Consider yourself fortunate."',
            '+15% surrender rate for future enemies.',
            'von Stahl becomes sympathetic ally in Act 4.',
            'Possible defection offer in Act 4 if campaign progresses well.'
        ],
        "pragmatic_respected": [
            '"Efficiency has its place. I respect that," '
            'von Stahl\'s expression is unreadable. "But make no mistake."',
            'Neutral AI behavior, standard surrender rates.',
            'No special ally/enemy status.'
        ],
        "ruthless_questioning": [
            '"Butchery changes nothing," von Stahl says, his voice quieter than before. '
            '"But it makes me question whether we are fighting for the right reasons."',
            'von Stahl\'s respect erodes. 20% chance he offers defection in Act 4.',
            'Possible defection: von Stahl switches sides if moral conditions met '
            '(Compassion >= 3, Honor >= 2).'
        ],
        "extreme_ruthless": [
            '"You have become what we fight against," von Stahl says slowly. '
            '"I cannot unsee what you have done."',
            'von Stahl becomes definitive adversary.',
            'Elite German units deployed against unit in Acts 4-5.',
            'Personal vendetta: von Stahl targets unit specifically in final Berlin mission.'
        ]
    }

    # Determine von Stahl's stance based on compassion history and honor
    total_compassion = sum(compassion_history) if compassion_history else 0

    if total_compassion >= 3 and honor >= 2:
        return lines["merciful_respected"]
    elif total_compassion >= 1 and honor >= 1:
        return lines["pragmatic_respected"]
    elif total_compassion <= -3:
        return lines["ruthless_questioning"]
    else:
        return lines["extreme_ruthless"]


# ============================================================
# MARA VANCE INTERNAL MONOLOGUE
# ============================================================

def mara_monologue(compassion, pragmatism, honor, decision_context):
    """
    Mara's internal thoughts after each major decision, reflecting
    the three-axis moral ledger state.
    """
    thoughts = []

    # Compassion axis reflection
    if compassion >= 3:
        thoughts.append(
            '"Every life has value," Mara thinks. "Even the enemy\'s." '
            'She touches the crucifix at her neck. "That is what we are truly fighting for."'
        )
    elif compassion <= -3:
        thoughts.append(
            '"Reality," Mara thinks, staring at the battlefield. '
            '"Mercy is a luxury we cannot afford. One less or one more '
            'enemy makes no difference to the outcome. The war is won '
            'by those willing to do what must be done."'
        )
    elif compassion >= 1:
        thoughts.append(
            '"I wish I could save everyone," Mara thinks, '
            'but pragmatism demands choices. Some must suffer so '
            'others may live. That is the mathematics of war."'
        )
    elif compassion <= -1:
        thoughts.append(
            '"The math is simple," Mara thinks. "We kill, they kill." '
            'More bodies mean fewer problems later. That is the '
            'only way home."'
        )
    else:
        thoughts.append(
            '"Balance," Mara thinks. "We do what must be done, '
            'when it must be done. That is how we survive."'
        )

    # Pragmatism axis reflection
    if pragmatism >= 4:
        thoughts.append(
            '"The mission comes first," Mara resolves. '
            '"Every resource, every minute, every life is weighed '
            'against the objective. That is how we win."'
        )
    elif pragmatism <= -3:
        thoughts.append(
            '"I have no patience for sentiment," Mara thinks. '
            '"Feelings get people killed. The only thing that matters '
            'is the objective and getting home."'
        )
    else:
        thoughts.append(
            '"A delicate balance," Mara thinks. '
            '"Mercy when it does not compromise the mission. '
            'Efficiency when it does. That is the art of command."'
        )

    # Honor axis reflection
    if honor >= 4:
        thoughts.append(
            '"I will not compromise my principles," Mara resolves. '
            '"Not for victory, not for survival. My word, my honor, '
            'is all that outlasts this war."'
        )
    elif honor <= -3:
        thoughts.append(
            '"What have I become?" Mara wonders. '
            '"The line between soldier and butcher grows harder to see. '
            'But I am still here. Still fighting. Is that not enough?"'
        )
    else:
        thoughts.append(
            '"Honor is a luxury," Mara thinks, '
            'but she tucks the thought away. "I will keep it close '
            'though. For when this is over, I will need to live with myself."'
        )

    # Decision-specific context
    if "execute" in decision_context.lower():
        thoughts.append(
            '"The officer begged," Mara remembers. '
            '"But the alternative was worse. My men. My mission. '
            'I made the call. Does it make me a monster—or a survivor?"'
        )
    elif "negotiate" in decision_context.lower():
        thoughts.append(
            '"Words saved lives," Mara reflects. '
            '"But at what cost? Time, resources, opportunities lost. '
            'Was the negotiation worth it, or did it merely delay the inevitable?"'
        )

    return " | ".join(thoughts)


# ============================================================
# KEY SCENE: MARA-SIMONE CONFRONTATION
# ============================================================

def mara_simone_confrontation(compassion, has_apologized, is_ruthless_path):
    """
    Confrontation between Mara and Simone after ruthless choices.
    Returns dialogue text and outcome.
    """
    if is_ruthless_path and not has_apologized:
        return {
            "dialogue": [
                '"Simone stares at Mara, her eyes hard."',
                '"You make the hard choices," Simone says coldly.',
                '"I make the choices necessary to win," Mara replies.',
                '"But at what cost?" Simone asks. '
                '"How many souls must you sacrifice before you are satisfied?"',
                '"Enough," Mara says. "We are going home."',
                '"Perhaps." Simone turns away. '
                '"But do not expect me to forget so easily."'
            ],
            "outcome": '-10 Resistance sentiment. Simone refuses team-up. '
                       '+[QUEST] Atonement: Save French civilian in Act 2 Mission 2 to restore relations',
            "moral_impact": '-2 Compassion (unless atonement quest completed)'
        }

    elif is_ruthless_path and has_apologized:
        return {
            "dialogue": [
                '"I am sorry, Simone," Mara says, her voice genuine.',
                '"An apology does not bring them back," Simone replies.',
                '"I know. But I must live with my choices."',
                '"And I must live with you," Simone acknowledges. '
                '"I will work with you. But the moral ledger is noted."',
                '"Understood, Simone. I will not forget."'
            ],
            "outcome": '+3 Resistance sentiment. Simone resumes cooperation, '
                       'but monitors moral ledger closely. +2 Compassion restored.',
            "moral_impact": '+2 Compassion restored; Simone cooperation resumed'
        }

    else:  # Non-ruthless path
        return {
            "dialogue": [
                '"We are still here," Simone says softly.',
                '"Against all odds," Mara agrees.',
                '"And we will keep fighting," Simone resolves.',
                '"For those who cannot," Mara adds. '
                '"For those who will never see home again."'
            ],
            "outcome": '+5 Resistance sentiment. Simone offers +5% intel reliability.',
            "moral_impact": '+1 Resistance sentiment permanent'
        }


# ============================================================
# KEY SCENE: MARA-KOWALSKI HEALING CONVERSATION
# ============================================================

def mara_kowalski_healing(ruthless_passive_active):
    """
    Conversation when Mara tries to heal Kowalski's wounds.
    Ruthless passives affect the interaction.
    """
    if ruthless_passive_active:
        return {
            "dialogue": [
                '"Your wounds, Sergeant," Mara says, bandages in hand.',
                '"I will attend to them, as I do to all my men."',
                '"You?" Kowalski glances at her. '
                '"You the one who had me executed, remember? For "the greater good."',
                '"I had to make the call," Mara replies firmly. '
                '"For the mission. For my men."',
                '"Then do not expect gratitude," Kowalski says. '
                '"But I will still fight beside you. That much is clear."'
            ],
            "outcome": 'Mara heals Kowalski, but -25% healing efficiency '
                       'on Kowalski for 3 missions (passive active).',
            "moral_impact": '-3 Compassion. Kowalski "Butcher" demerit: '
                           'enemy troops 10% more likely to fight to death'
        }

    else:
        return {
            "dialogue": [
                '"Your wounds, Sergeant," Mara says, bandages in hand.',
                '"Thank you, Mara," Kowalski accepts. '
                '"I had forgotten what it felt like to be cared for."',
                '"We all need care sometimes," she replies. '
                '"No one fights alone."',
                '"Amen to that," Kowalski says, relaxing slightly.'
            ],
            "outcome": 'Normal healing. No efficiency penalty.',
            "moral_impact": '+1 Compassion. Unit morale +2'
        }


# ============================================================
# KEY SCENE: MARA-VON STAHL ENCOUNTER
# ============================================================

def mara_von_stahl_encounter(compassion_total, honor, act_number=2):
    """
    Encounter with German commander von Stahl. Reaction depends on
    cumulative moral ledger state.
    """
    if compassion_total >= 3 and honor >= 2:
        return {
            "dialogue": [
                '"Oberleutnant von Stahl rises."',
                '"Mara Vance. I recall our paths crossing briefly."',
                '"A rare officer who respects the rules of war."',
                '"I will hesitate to order my men against you."',
                '"Consider yourself fortunate."',
                ' von Stahl extends a brief nod.'
            ],
            "outcome": '+15% surrender rate for future enemies. '
                       f'von Stahl ally potential in Act 4.',
            "moral_impact": '+1 Honor. von Stahl respect established.'
        }

    elif compassion_total <= -3:
        return {
            "dialogue": [
                '"Oberleutnant von Stahl rises."',
                '"Mara Vance. I have heard reports."',
                '"Butchery changes nothing," von Stahl says. '
                '"But it makes me question whether we are fighting '
                'for the right reasons."',
                f'(Act {act_number}: von Stahl becomes adversary)'
            ],
            "outcome": 'von Stahl definitive adversary. '
                       'Elite German units deployed against unit. '
                       'Personal vendetta in final mission.',
            "moral_impact": '-2 Honor. von Stahl hostility established.'
        }

    else:
        return {
            "dialogue": [
                '"Oberleutnant von Stahl rises."',
                '"Mara Vance. You are as competent as they say."',
                '"Efficiency has its place. I respect that."',
                f'(Act {act_number}: neutral stance, standard AI behavior)',
                '"But make no mistake. I am a soldier first."'
            ],
            "outcome": 'Neutral relationship with von Stahl. '
                       'Standard surrender rates, no special advantages.',
            "moral_impact": '+-0. No significant change.'
        }


# ============================================================
# EXPORT FOR GAME INTEGRATION
# ============================================================

__all__ = [
    "simone_dialogue",
    "kowalski_dialogue",
    "von_stahl_dialogue",
    "mara_monologue",
    "mara_simone_confrontation",
    "mara_kowalski_healing",
    "mara_von_stahl_encounter"
]