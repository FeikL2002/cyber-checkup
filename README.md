# Small Business Cyber Checkup

## The Client and the Problem

Ridgeline Hardware and Supply needs a quick way to check basic security habits across backups, software updates, multifactor authentication, shared accounts, and phishing defenses, and see which fixes to tackle first.

## Why It Matters

Small hardware and supply stores rely on inventory files, point-of-sale and email accounts, and everyday staff habits. A single missed backup check, unpatched system, shared password, or spoofed payment request can disrupt store operations or expose sensitive business data.

- According to [CISA's Cost of a Cyber Incident study](https://www.cisa.gov/sites/default/files/2024-10/CISA-OCE%20Cost%20of%20Cyber%20Incidents%20Study_508.pdf), per-incident cyber losses vary widely across datasets, with median estimates starting around $56,000 and averages reaching hundreds of thousands to millions of dollars—costs that can easily strain a small store.
- As detailed in [FBI Business Email Compromise guidance](https://www.fbi.gov/news/stories/business-e-mail-compromise-on-the-rise), attackers regularly spoof addresses and hijack email threads to request fraudulent wire transfers or payments, which is why verifying unexpected payment requests by phone is a critical defense.

## What the Tool Does

This tool will help the owner of Ridgeline Hardware and Supply answer a few yes-or-no questions about security and see what to fix first. It scores answers out of 15, re-prompts blank or invalid responses, collects recommended fixes for any `"no"` answers, and lets the owner run another checkup or type `quit`.

## About the Data

Ridgeline Hardware and Supply and its 15 checklist questions are fictional scenario data created for this course/project checkup rather than pulled from a real store database or live customer dataset. The 15 yes-or-no questions are grouped into five categories (`Backups`, `Software updates`, `Multifactor authentication` / `Multifactor Authentication`, `Shared Accounts`, and `Phishing`), with each question awarding `1` point for `"yes"` and `0` points plus a targeted fix message for `"no"`.

## How to Run

1. Open `app.py` in VS Code or a terminal with Python 3 installed.
2. Run `python app.py` (or `python3 app.py`).
3. Answer each prompt with `yes` or `no` (spaces and capitalization are ignored).
4. Review your score and recommended fixes, then press **Enter** for another checkup or type `quit` to exit.

### Sample Run

```text
Have you ever tried getting your inventory file back from a backup? (yes/no) maybe
Please enter 'yes' or 'no'.
Have you ever tried getting your inventory file back from a backup? (yes/no) yes
1 point
...
When you get an unexpected request for a payment, wire transfer, or gift card, do you confirm it by calling a known phone number? (yes/no) no
0 points. Verify any unusual financial or credential request through a trusted phone number or in person before acting on it.

Final score: 14/15
Recommended fixes:
- Verify any unusual financial or credential request through a trusted phone number or in person before acting on it.

Press Enter to run another checkup, or type 'quit' to exit: quit
```

## Test Results

| What you typed | Expected result | Actual result | Pass or fail |
| --- | --- | --- | --- |
| `maybe` on Question 1 | Ask Question 1 again | Asked Question 1 again | Pass |
| `yes` on Questions 1–14 | Award 1 point per question and continue | Awarded 1 point per question and continued | Pass |
| `no` on Question 15 | Award 0 points, save fix, and finish with `14/15` and phone verification reminder | Finished with `14/15` and reminder to verify financial/credential requests by phone | Pass |
| Uppercase `YES` on question 1, then yes to the rest | Accept uppercase on the first try | Question 1 appeared once. Final score was 15/15. | Pass |
| `yes` with two spaces on either side on question 1, then yes to the rest | Ignore the spaces and award the point | Question 1 appeared once. Final score was 15/15. | Pass |
| Press Return on question 1, then answer yes to all 15 | Ask the same question again and score it once | The yes/no reminder appeared once. Question 1 appeared twice. Final score was 15/15. | Pass |
| Answer yes to all 15 | Award every point and recommend no fixes | Printed “Final score: 15/15” and “There are no recommended fixes.” | Pass |
| Answer no to all 15 | Score zero and list a fix for each question | Printed “Final score: 0/15” and listed all 15 matching fixes. | Pass |
| Answer no to all, press Return to restart, then answer yes to all | Reset the score and fixes for the second run | First run scored 0/15. Second run scored 15/15 with no recommended fixes. | Pass |
| Type `quit` at the prompt after the results | Exit before starting a second checkup | The program exited successfully after one result. Question 1 appeared only once. | Pass |
| `  YES  ` on Question 1 | Award 1 point and move to Question 2 | Awarded 1 point and moved to Question 2 | Pass |

| # | Test | Expected result | Actual result | Pass or fail |
|---|---|---|---|---|
| 1 | Run with a valid CSV | The checkup loads all 15 questions | Loaded all 15 questions from `questions.csv` | Pass |
| 2 | Temporarily rename `questions.csv` | A clear missing-file message appears | `Could not load questions: [Errno 2] No such file or directory: 'questions.csv'` | Pass |
| 3 | Put `one` in a `points` column | A clear load error appears | `Could not load questions: invalid literal for int() with base 10: 'one'` | Pass |
| 4 | Ask for software updates | The software update fixes appear | Printed the 3 fixes from the Software updates category | Pass |
| 5 | Ask about `phish` | The phishing fixes appear | Printed the 3 fixes from the Phishing category | Pass |
| 6 | Ask about backups | The backup fixes appear | Printed the 3 fixes from the Backups category | Pass |
| 7 | Ask “What time is it?” | The program explains what it can answer and gives an example | Returned the fallback suggestion for backups | Pass |
| 8 | Enter room `JL357` and 35 students | The 15-computer shortage and one-line summary appear | Printed 20 available, short by 15, and `JL357 is not ready: 1 item short.` | Pass |
| 9 | Enter room `JL357` and 20 students | Equality handles zero shortage | Printed 20 available, short by 0 | Pass |
| 10 | Enter `thirty`, then `35` | The program asks again and accepts `35` | Printed a positive-whole-number reminder, then accepted `35` | Pass |
| 11 | Enter `-5`, then `35` | The program asks again and accepts `35` | Printed a positive-whole-number reminder, then accepted `35` | Pass |
| 12 | Enter `banana` at the menu | A friendly message appears and the menu returns | Printed `Please choose 1, 2, 3, or 4.` and displayed the menu again | Pass |

## User Test

No classmate was available to run the observe-and-change session in this environment. A full in-person User Test should be completed before final submission, recording what the classmate tried, where they hesitated, and any resulting change.

## Known Limitation

This is a command-line script with no saved history between sessions, no weighted scoring across questions, and no automatic verification of whether security controls are actually configured on store devices.
