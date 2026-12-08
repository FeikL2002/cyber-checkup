questions = [
    {
        "question": "Have you ever tried getting your inventory file back from a backup?",
        "category": "Backups",
        "points": 1,
        "fix": "Restore a copy of the inventory file to a separate folder and check that it opens.",
    },
    {
        "question": "Does your inventory file get backed up automatically?",
        "category": "Backups",
        "points": 1,
        "fix": "Set up a regular backup schedule for your inventory file.",
    },
    {
        "question": "Do you keep a backup of your inventory that stays disconnected from the store computer?",
        "category": "Backups",
        "points": 1,
        "fix": "Keep a backup on a separate drive and disconnect it when the backup finishes.",
    },
    {
        "question": "Are your store computers set to install security updates automatically?",
        "category": "Software updates",
        "points": 1,
        "fix": "Turn on automatic security updates on each store computer.",
    },
    {
        "question": "Does someone check for updates that still need a restart to finish?",
        "category": "Software updates",
        "points": 1,
        "fix": "Assign someone to check for pending restarts and restart the computers after closing.",
    },
    {
        "question": "Does the company that makes your inventory software still provide security updates for your version?",
        "category": "Software updates",
        "points": 1,
        "fix": "Ask the software provider how to upgrade to a version that still gets security updates.",
    },
    {
        "question": "Does your work email require a second sign-in check when you use a new device?",
        "category": "Multifactor authentication",
        "points": 1,
        "fix": "Turn on multifactor authentication for the owner’s email account.",
    },
    {
        "question": "Does every account that can change your store’s security settings require a second sign-in check?",
        "category": "Multifactor authentication",
        "points": 1,
        "fix": "Require multifactor authentication for every administrator account.",
    },
    {
        "question": "Do you use a passkey or hardware security key to sign in to your work email?",
        "category": "Multifactor Authentication",
        "points": 1,
        "fix": "Set up a passkey or hardware security key on your work email account.",
    },
    {
        "question": "When someone leaves your store, do you change any shared passwords they knew?",
        "category": "Shared Accounts",
        "points": 1,
        "fix": "Change all shared passwords immediately whenever an employee or contractor leaves.",
    },
    {
        "question": "Does each employee use their own individual login for store systems instead of sharing one account?",
        "category": "Shared Accounts",
        "points": 1,
        "fix": "Create separate named user accounts for each employee so activity can be traced to an individual.",
    },
    {
        "question": "When a store tool requires a shared login, do you keep the password in a password manager instead of on paper or in chat?",
        "category": "Shared Accounts",
        "points": 1,
        "fix": "Move any necessary shared credentials into an access-controlled password manager and restrict who can view them.",
    },
    {
        "question": "When an urgent email asks you to click a link and sign in, do you open the site from your own bookmark instead of clicking the link?",
        "category": "Phishing",
        "points": 1,
        "fix": "Verify urgent account alerts by going to the official website directly rather than clicking links in emails.",
    },
    {
        "question": "Do you check the sender's full email address and domain for subtle misspellings before trusting a request?",
        "category": "Phishing",
        "points": 1,
        "fix": "Inspect the full sender address and domain name for lookalike spellings before replying, clicking, or sharing information.",
    },
    {
        "question": "When you get an unexpected request for a payment, wire transfer, or gift card, do you confirm it by calling a known phone number?",
        "category": "Phishing",
        "points": 1,
        "fix": "Verify any unusual financial or credential request through a trusted phone number or in person before acting on it.",
    },
]

# Question: Have you ever tried getting your inventory file back from a backup?
# Category: Backups
# Points: 1 for yes, 0 for no
# Fix for a no: Restore a copy of the inventory file to a separate folder. Open it and check that the inventory is there.

# 1. Keep the 15 questions as they are. Start with the scoring loop below.
# 2. Move the loop into a function named score_answers(questions).
#    Start the score at zero and the list of fixes empty for each checkup.
# 3. For each question, ask for yes or no. Ignore extra spaces and capital letters.
#    Yes: add the question's points. No: save that question's fix.
#    Blank or invalid answer: ask the same question again.
# 4. Return the score and the list of fixes when all 15 answers are in.
# 5. Write a second function named show_results to print the score and fixes.
#    If the list is empty, tell the owner there are no recommended fixes.
# 6. Call the two functions in order. Let the owner run another checkup or type quit.
# 7. Test: type "maybe" on question 1. It should ask question 1 again.
#    Then answer yes to the first 14 and no to the last.
#    Expect 14/15 and the reminder to verify the payment request by phone.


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


while True:
    score, fixes = score_answers(questions)
    show_results(score, len(questions), fixes)

    choice = input("\nPress Enter to run another checkup, or type 'quit' to exit: ").strip().lower()
    if choice == "quit":
        break