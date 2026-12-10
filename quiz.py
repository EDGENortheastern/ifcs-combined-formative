def get_questions():
    return [
        ("What is 2 + 2? ", "4"),
        ("What is 3 + 3? ", "6"),
        ("What is 5 + 5? ", "10")
    ]


def check_answer(answer, correct_answer):
    return answer == correct_answer


def get_feedback(is_correct):
    if is_correct:
        return "Correct!"
    return "Incorrect!"


def calculate_score(results):
    return sum(results)