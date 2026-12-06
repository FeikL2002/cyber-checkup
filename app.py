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
]# Practice record 1
# Question: Have you ever tried getting your inventory file back from a backup?
# Category: Backups
# Points: 1 for yes, 0 for no
# Fix for a no: Restore a copy of the inventory file to a separate folder. Open it and check that the inventory is there.
score = 0
for question in questions:
    answer = input(question["question"] + " (yes/no) ").strip().lower()
    if answer == "yes":
        print(f'{question["points"]} point')
        score += question["points"]
    elif answer == "no":
        print("0 points.", question["fix"])
print(f"Final score: {score} out of {len(questions)}")
