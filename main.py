from quiz import (
    get_questions, # Returns quiz questions
    check_answer, # Checks answer correctness
    get_feedback, # Generates feedback
    calculate_score # Calculates the final score
)


def main():
    results = []

    for question, correct_answer in get_questions():
        answer = input(question)
        is_correct = check_answer(answer, correct_answer)
        results.append(is_correct)
        print(get_feedback(is_correct))

    print(f"Your score is {calculate_score(results)}/3.")


if __name__ == "__main__":  # Runs main() only when executed directly
    main()