To get your USER_GUIDE.md into the client-version branch of FeikL2002/cyber-checkup, make sure you switch branches on GitHub before creating the file—right now, your repo view is on master.

1. Create USER_GUIDE.md on the client-version Branch
On the repository page, click the master branch dropdown on the left (above the file list) and select client-version.

Click Add file → Create new file.

Name the file USER_GUIDE.md.

Paste the staff guide below into the editor, then click Commit changes... directly to client-version.

2. Draft USER_GUIDE.md for Ridgeline Hardware and Supply
This draft covers everything staff and the owner need based on your current README.md and test behaviors:

Markdown
# Ridgeline Hardware and Supply — Cyber Checkup User Guide

## What This Tool Is For
This checkup helps Ridgeline Hardware and Supply review basic cybersecurity habits across **16 yes-or-no questions** covering backups, software updates, multi-factor authentication (MFA), shared accounts, and phishing. After answering, the tool calculates a risk score and tells you which security fix to tackle first.

---

## Before You Start
Make sure you have **Python 3** installed and that **`app.py`** and **`questions.csv`** are saved in the **same folder**.

---

## How to Run the Program
1. Open your computer's terminal or command prompt inside the folder containing `app.py` and `questions.csv`.
2. Run the program:
   - **Windows:** `py app.py`
   - **macOS / Linux:** `python3 app.py`
3. Type a menu number (`1`, `2`, `3`, or `4`) and press **Return / Enter**.
   - Pressing **Return** on a blank line at a follow-up prompt returns you to the main menu.

---

## Using the Main Menu
- **Option 1 — Take the Security Checkup:** Answer each of the 16 questions by typing `yes` or `no` (not case-sensitive) and pressing **Return**. If you enter anything else, the program will ask you to re-enter your answer.
- **Option 2 — Ask a Question:** Type a plain-English question about security terms or fixes. Examples:
  - *"What does MFA mean?"* or *"What does multi-factor authentication mean?"*
  - *"What should I fix first?"*
  - *"Tell me about backups"* or *"Ask about phishing"*
- **Option 3 — View Summary & Risk Level:** Displays your total score, category breakdown, overall risk level, and your top-priority fix. *(You must complete Option 1 before viewing a summary.)*
- **Option 4 — Quit:** Exits the program. **Note:** Closing the program clears your session results.

---

## Understanding Your Results
- **Low Risk (75% or higher):** Strong baseline security; keep maintaining your current habits.
- **Moderate Risk (50% to 74%):** Some key protections are missing; work through the listed fixes starting from the top.
- **High Risk (Below 50%):** Critical gaps exist (such as missing backups or shared logins); address the top recommended fix right away.

Fixes are ordered by **point value** so the highest-impact security task always appears first. If you retake the checkup in the same session, your new answers automatically replace the previous score.

---

## Troubleshooting
- **"Cannot find questions.csv":** Make sure `questions.csv` is in the exact same folder as `app.py` and has not been renamed.
- **CSV Load Error (points error):** If someone edited `questions.csv`, verify that every row has a positive whole number (e.g., `1`, `2`, `3`) in the points column and that the file is saved as **UTF-8 CSV** with the original headers intact.
- **"Please choose a number from 1 to 4":** Only enter `1`, `2`, `3`, or `4` at the main menu.
3. Double-Check Before Turning It In
Switch to client-version and confirm USER_GUIDE.md appears right alongside app.py and questions.csv.

Since your latest v1.o Client Handoff release was published 8 minutes ago, check whether your instructor expects the release tag updated or if having USER_GUIDE.md committed to client-version is sufficient.