import random
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_FILE = os.path.join(BASE_DIR, "questions.txt")
SCORES_FILE = os.path.join(BASE_DIR, "scores.txt")

def load_questions():
    questions = []

    if os.path.exists(QUESTIONS_FILE):
        with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                if "|" in line:

                    question, answer = line.split("|")

                    questions.append({
                        "question": question,
                        "answer": answer.lower()
                    })

    return questions


def save_score(score, total):

    with open(
        SCORES_FILE,
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            f"Score: {score}/{total}\n"
        )


def evaluate_result(score, total):

    percentage = (
        score / total
    ) * 100

    if percentage >= 90:
        return "Outstanding"

    elif percentage >= 75:
        return "Excellent"

    elif percentage >= 60:
        return "Good"

    elif percentage >= 40:
        return "Average"

    else:
        return "Needs Improvement"


def start_quiz():

    questions = load_questions()

    if not questions:

        print(
            "\nNo questions available!"
        )

        return

    random.shuffle(
        questions
    )

    score = 0

    print("\nQuiz Started")

    print("=" * 50)

    for number, item in enumerate(
        questions,
        start=1
    ):

        print(
            f"\nQuestion {number}"
        )

        print(
            item["question"]
        )

        answer = input(
            "Your Answer: "
        ).strip().lower()

        if (
            answer
            ==
            item["answer"]
        ):

            print(
                "Correct"
            )

            score += 1

        else:

            print(
                "Wrong"
            )

            print(
                f"Correct Answer: "
                f"{item['answer']}"
            )

    save_score(
        score,
        len(questions)
    )

    print("\n" + "=" * 50)

    print(
        f"Final Score: "
        f"{score}/{len(questions)}"
    )

    print(
        f"Performance: "
        f"{evaluate_result(score, len(questions))}"
    )

    print("=" * 50)


def view_history():

    print(
        "\n===== HISTORY ====="
    )

    if not os.path.exists(
        SCORES_FILE
    ):

        print(
            "No records found!"
        )

        return

    with open(
        SCORES_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        data = file.read()

        if data:

            print(data)

        else:

            print(
                "History Empty!"
            )


def menu():

    while True:

        print("\n")

        print("=" * 50)

        print(
            "GENERAL KNOWLEDGE QUIZ"
        )

        print("=" * 50)

        print("1. Start Quiz")
        print("2. View History")
        print("3. Exit")

        choice = input(
            "\nEnter Choice: "
        )

        if choice == "1":

            start_quiz()

        elif choice == "2":

            view_history()

        elif choice == "3":

            print(
                "\nThank You!"
            )

            break

        else:

            print(
                "Invalid Choice!"
            )


menu()