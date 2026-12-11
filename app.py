import csv
import re
from pathlib import Path


def load_data(filename):
    fields = ("question", "category", "points", "fix")
    loaded_questions = []
    with open(filename, newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file, strict=True)
        if sorted(reader.fieldnames or []) != sorted(fields):
            raise ValueError("Use these four column names: question, category, points, fix.")

        for row in reader:
            if None in row:
                raise ValueError(f"Line {reader.line_num} has extra values. Put text containing commas in double quotes.")
            for field in fields:
                if not (row[field] or "").strip():
                    raise ValueError(f"Fill in the {field} field on line {reader.line_num}.")
            try:
                row["points"] = int(row["points"])
            except ValueError:
                raise ValueError(f"Use a whole number for points on line {reader.line_num}.") from None
            if row["points"] <= 0:
                raise ValueError(f"Use at least 1 point on line {reader.line_num}.")
            loaded_questions.append(row)

    if not loaded_questions:
        raise ValueError("Add at least one question below the column names.")
    return loaded_questions


def answer_question(text, fixes=None):
    words = re.findall(r"[a-z0-9]+", text.lower())
    # Treat "multi-factor" and "multi factor" as the same topic as "multifactor".
    topic = " ".join(words).replace("multi fact", "multifact")
    if "mfa" in words or "multifact" in topic:
        return "Multi-factor authentication means proving it’s you in two different ways when you sign in, like entering your password and then approving a prompt on your phone."
    if "first" in words and ("fix" in words or "fixes" in words):
        if fixes is None:
            return "Take the checkup first so I can suggest a fix based on your answers."
        if not fixes:
            return "Your answers flagged no fixes in this checkup."
        first_fix = max(fixes, key=lambda item: item["points"])
        return f'Start here: {first_fix["fix"]}'
    text = text.lower().strip()
    topic_words = {
        "backups": ("backup",),
        "software updates": ("update", "restart"),
        "multifactor authentication": ("multifactor", "mfa", "passkey"),
        "shared accounts": ("shared account", "shared password", "shared login"),
        "phishing": ("phish",),
    }
    fixes_for_topic = []
    for question in questions:
        category = question["category"].lower()
        category_words = topic_words.get(category, (category,))
        if any(category_word in text for category_word in category_words):
            fixes_for_topic.append(question["fix"])
    if fixes_for_topic:
        return "\n".join(f"- {fix}" for fix in fixes_for_topic)
    return 'Try "What should I fix first?" or "What does MFA mean?"'


def run_checkup(questions):
    score = 0
    fixes = []
    category_scores = {}
    for question in questions:
        category = question["category"]
        points = question["points"]
        totals = category_scores.setdefault(category, {"earned": 0, "possible": 0})
        totals["possible"] += points
        prompt = question["question"] + " (yes/no) "
        answer = input(prompt).strip().lower()
        while answer not in ("yes", "no"):
            print("Please enter yes or no.")
            answer = input(prompt).strip().lower()
        if answer == "yes":
            print(f'{question["points"]} point')
            score += points
            totals["earned"] += points
        else:
            fixes.append(question)
            print("0 points.", question["fix"])
    possible_points = sum(totals["possible"] for totals in category_scores.values())
    print(f"Final score: {score} out of {possible_points}")
    return score, fixes, category_scores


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
            if answer == "no":
                print("0 points.", question["fix"])
                fixes.append(question["fix"])
                break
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


try:
    questions = load_data(Path(__file__).with_name("questions.csv"))
except FileNotFoundError:
    raise SystemExit("Cannot find questions.csv. Put it in the same folder as app.py and try again.")
except OSError:
    raise SystemExit("Cannot read questions.csv. Check that you have permission to open it and try again.")
except UnicodeDecodeError:
    raise SystemExit("Cannot read questions.csv. Save it as a UTF-8 CSV and try again.")
except csv.Error:
    raise SystemExit("Cannot read questions.csv. Check the quotation marks in the file and try again.")
except ValueError as error:
    raise SystemExit(f"Cannot use questions.csv. {error}")

def main():
    while True:
        print("\nRidgeline Hardware and Supply")
        print("1. Run the security checkup")
        print("2. Ask a plain-language question")
        print("3. Check room readiness")
        print("4. Quit")
        choice = input("Choose 1, 2, 3, or 4: ").strip()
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


if __name__ == "__main__":
    main()
