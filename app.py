import csv
from pathlib import Path


def load_data(csv_path):
    try:
        with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            return [
                {
                    "question": row["question"].strip(),
                    "category": row["category"].strip(),
                    "points": int(row["points"]),
                    "fix": row["fix"].strip(),
                }
                for row in reader
            ]
    except (OSError, csv.Error, KeyError, ValueError) as error:
        print(f"Could not load questions: {error}")
        return None


questions = load_data(Path(__file__).with_name("questions.csv"))
if questions is None:
    raise SystemExit(1)


def score_answers(questions):
    score = 0
    fixes = []

    for question in questions:
        while True:
            answer = input(question["question"] + " (yes/no) ").strip().lower()
            if answer == "yes":
                print(f'{question["points"]} point')
                score += question["points"]
                break
            elif answer == "no":
                print("0 points.", question["fix"])
                fixes.append(question["fix"])
                break
            else:
                print("Please enter 'yes' or 'no'.")

    return score, fixes


def show_results(score, total_questions, fixes):
    print(f"\nFinal score: {score}/{total_questions}")
    if not fixes:
        print("There are no recommended fixes.")
    else:
        print("Recommended fixes:")
        for fix in fixes:
            print(f"- {fix}")


def answer_question(text):
    text = text.lower().strip()
    topic_words = {
        "backups": ("backup",),
        "software updates": ("update", "restart"),
        "multifactor authentication": ("multifactor", "mfa", "passkey"),
        "shared accounts": ("shared account", "shared password", "shared login"),
        "phishing": ("phish",),
    }
    fixes = []
    for question in questions:
        category = question["category"].lower()
        words = topic_words.get(category, (category,))
        if any(word in text for word in words):
            fixes.append(question["fix"])
    if not fixes:
        return "I can suggest fixes by topic. Try: What should I do about backups?"
    return "\n".join(f"- {fix}" for fix in fixes)


def check_room_readiness():
    room = input("Enter room number (for example, JL357): ").strip()
    while not room:
        print("Please enter a room number.")
        room = input("Enter room number (for example, JL357): ").strip()

    while True:
        student_text = input("Enter the number of students: ").strip()
        try:
            students = int(student_text)
        except ValueError:
            print("Please enter a positive whole number.")
            continue
        if students <= 0:
            print("Please enter a positive whole number.")
            continue
        break

    available_computers = 20
    shortage = max(students - available_computers, 0)

    print(
        f"Computer: {available_computers} available for {students} students. "
        f"Short by {shortage}. Also available: JL354 (12). "
        f"{room} is not ready: 1 item short."
    )


def print_menu():
    print("\nRidgeline Hardware and Supply")
    print("1. Run the security checkup")
    print("2. Ask a plain-language question")
    print("3. Check room readiness")
    print("4. Quit")


def main():
    print_menu()
    while True:
        choice = input("\nChoose 1, 2, 3, or 4: ").strip()
        if choice == "1":
            score, fixes = score_answers(questions)
            show_results(score, len(questions), fixes)
        elif choice == "2":
            text = input("What would you like help with? ").strip()
            print(answer_question(text))
        elif choice == "3":
            check_room_readiness()
        elif choice == "4":
            break
        else:
            print("Please choose 1, 2, 3, or 4.")
        print_menu()


if __name__ == "__main__":
    main()