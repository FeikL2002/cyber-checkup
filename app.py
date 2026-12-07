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

# Practice record 1
# Question: Have you ever tried getting your inventory file back from a backup?
# Category: Backups
# Points: 1 for yes, 0 for no
# Fix for a no: Restore a copy of the inventory file to a separate folder. Open it and check that the inventory is there.
fixes = None
while True:
    print("Ridgeline Hardware and Supply — Cyber Checkup")
    print("1. Take the security checkup")
    print("2. Ask a question")
    print("3. View risk level and recommended fixes")
    print("4. Quit")
    choice = input("Choose 1, 2, 3, or 4: ").strip()
    if choice not in ("1", "2", "3", "4"):
        print("Please choose a number from 1 to 4.")
        continue
    if choice == "4":
        raise SystemExit

    if choice == "3" and fixes is None:
        print("Take the security checkup first. Choose 1 from the menu.")
        continue

    if choice == "1":
        score, fixes, category_scores = run_checkup(questions)
    elif choice == "3":
        print(f"Points earned: {score}")
        possible_points = sum(question["points"] for question in questions)
        percent = 100 * score / possible_points if possible_points else None
        if percent is None:
            print("Risk level unavailable because this checkup has no possible points.")
        else:
            if percent >= 75:
                risk_level = "Low"
            elif percent >= 50:
                risk_level = "Moderate"
            else:
                risk_level = "High"
            print(f"Risk level: {risk_level} ({percent:g}% of possible points earned)")
        print("Points by category")
        for category, totals in category_scores.items():
            print(f'{category}: {totals["earned"]}/{totals["possible"]}')
        if fixes:
            print("Recommended fixes, highest priority first")
            ranked_fixes = sorted(fixes, key=lambda item: item["points"], reverse=True)
            for rank, item in enumerate(ranked_fixes, start=1):
                print(f'{rank}. {item["fix"]}')
            print(f'Your first step: {ranked_fixes[0]["fix"]}')
        else:
            print("Your answers flagged no fixes.")
        continue

    while True:
        try:
            follow_up = input("Ask a question about your results, or press Return to finish: ")
        except EOFError:
            break
        if not follow_up.strip():
            break
        print(answer_question(follow_up, fixes))
