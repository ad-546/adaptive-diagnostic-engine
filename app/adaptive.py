def update_ability(current_ability, correct):

    step = 0.1

    if correct:
        current_ability += step
    else:
        current_ability -= step

    # keep ability between 0.1 and 1.0
    current_ability = max(0.1, min(1.0, current_ability))

    return current_ability
def choose_question(ability, questions):

    questions_sorted = sorted(
        questions,
        key=lambda q: abs(q["difficulty"] - ability)
    )

    return questions_sorted[0]

