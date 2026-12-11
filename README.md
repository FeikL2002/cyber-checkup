# Small Business Cyber Checkup

## The Client and the Problem

Ridgeline Hardware and Supply is a fictional twelve-person business. Its owner handles IT and wants to know which security task to tackle first.

## Why It Matters

If the inventory computer fails, the store needs a backup it can restore. If a supplier emails new payment details, staff need a way to check the request before money changes hands.

## What the Tool Does

This tool will help the owner of Ridgeline Hardware and Supply answer a few yes-or-no questions about security and see what to fix first.

## About the Data

The 16 yes-or-no questions cover backups, software updates, multifactor authentication, shared accounts, and phishing. Each row in `questions.csv` contains a question, category, positive whole-number point value, and suggested fix. To update a question, edit the CSV in a spreadsheet, keep the headers, and save it as UTF-8 CSV.

A yes earns the points for that question. A no adds its fix to the summary. The program divides earned points by possible points. This project's cutoffs are low risk at 75% or higher, moderate at 50% to below 75%, and high below 50%. Higher-point fixes come first. Ties follow the order of the questions in the CSV.

Background reading used in developing the question notes includes [CISA’s Your Data toolkit](https://www.cisa.gov/sites/default/files/publications/Cyber%20Essentials%20Toolkit%205%2020201015_508.pdf#page=2) and [CISA’s Cyber Essentials Starter Kit](https://www.cisa.gov/sites/default/files/publications/Cyber%20Essentials%20Starter%20Kit_03.12.2021_508_0.pdf#page=4).

## How to Run

1. Open the `client-version` branch on GitHub. Choose **Code → Download ZIP** and extract it, or clone the branch. Keep `app.py` and `questions.csv` together.
2. With Python 3 installed, open a terminal in the extracted project folder. Run `python3 app.py` on macOS or Linux, or `py app.py` on Windows. The program uses the Python standard library.
3. Enter a menu number and press Return. A blank Return at the follow-up prompt takes you back to the menu. Choose 4 to quit.

## Test Results

The following runs exercised the client menu with scripted keyboard input. File-error tests used temporary copies. The actual-result column gives a relevant excerpt from each run.

| Input or setup | Expected result | Actual output (excerpt) | Result |
| --- | --- | --- | --- |
| Ask: What does multi-factor authentication mean? | Explain the second sign-in check. | Multi-factor authentication means proving it’s you in two different ways when you sign in | Pass |
| Ask: What is MFA? | Explain the second sign-in check. | Multi-factor authentication means proving it’s you in two different ways when you sign in | Pass |
| Ask: Explain multi-fact | Explain the second sign-in check. | Multi-factor authentication means proving it’s you in two different ways when you sign in | Pass |
| Ask which fixes to do first before taking the checkup. | Recognize the plural and request a checkup. | Take the checkup first so I can suggest a fix based on your answers. | Pass |
| Ask: What time does the store open? | Offer a supported example. | Try "What should I fix first?" or "What does MFA mean?" | Pass |
| Choose 3 before answering any questions. | Prompt the owner to take the checkup. | Take the security checkup first. Choose 1 from the menu. | Pass |
| At the menu enter −5, then thirty, then 4. | Reject both entries, show the menu again, then quit. | Please choose a number from 1 to 4. | Pass |
| On question 1 press Return, enter maybe, then YES with spaces. Answer yes to the rest. | Repeat question 1 twice and award its point once. | Final score: 16 out of 16 | Pass |
| Answer no only to automatic backups, then view the summary. | Earn 15/16, including 3/4 for Backups, and see the backup schedule fix. | Your first step: Set up a regular backup schedule for your inventory file. | Pass |
| After missing automatic backups, ask which fixes to do first. | Return the highest-priority missed action. | Start here: Set up a regular backup schedule for your inventory file. | Pass |
| Answer yes to the first 12 of 16. View the summary. | Report low risk at 75%. | Risk level: Low (75% of possible points earned) | Pass |
| Answer yes to the first 8 of 16. View the summary. | Report moderate risk at 50%. | Risk level: Moderate (50% of possible points earned) | Pass |
| Answer yes to the first 7 of 16. View the summary. | Report high risk at 43.75%. | Risk level: High (43.75% of possible points earned) | Pass |
| Answer yes to all 16. View the summary. | Report that there are no missed actions. | Your answers flagged no fixes. | Pass |
| Start a test copy with the question file missing. | Explain where to put the CSV. | Cannot find questions.csv. Put it in the same folder as app.py and try again. | Pass |
| Set the second test question’s points to two and start. | Identify the bad value and its line. | Use a whole number for points on line 3. | Pass |
| Set the second test question’s points to -5 and start. | Identify the bad value and its line. | Use at least 1 point on line 3. | Pass |
| With weights of 1 and 3 in a test CSV, answer no twice. | Put the three-point fix first. | Your first step: Second fix. | Pass |
| Take the checkup twice, first all no and then all yes. Choose 3. | Show only the newer score and clear the old fixes. | Your answers flagged no fixes. | Pass |

| # | Test | Expected result | Actual result | Pass or fail |
|---|---|---|---|---|
| 1 | Run with a valid CSV | The checkup loads all 16 questions | Loaded all 16 questions from `questions.csv` | Pass |
| 2 | Temporarily rename `questions.csv` | A clear missing-file message appears | Cannot find `questions.csv` in the app folder | Pass |
| 3 | Put `one` in a `points` column | A clear load error appears | Use a whole number for points on the affected line | Pass |
| 4 | Ask for software updates | The software update fixes appear | Printed the 3 fixes from the Software updates category | Pass |
| 5 | Ask about `phish` | The phishing fixes appear | Printed the phishing fixes | Pass |
| 6 | Ask about backups | The backup fixes appear | Printed the backup fixes | Pass |
| 7 | Ask “What time is it?” | The program explains what it can answer and gives an example | Returned the supported-topic fallback example | Pass |
| 8 | Earn exactly 75% | The risk boundary reports Low | Planning summary reported `Low (75% of possible points earned)` | Pass |
| 9 | Earn exactly 50% | The risk boundary reports Moderate | Planning summary reported `Moderate (50% of possible points earned)` | Pass |
| 10 | Earn below 50% | The risk level reports High | Planning summary reported `High (below 50% of possible points earned)` | Pass |
| 11 | Answer no to high-point fixes, then view planning | Missed fixes are ranked highest points first and category totals appear | The planning summary listed fixes in descending points and a category summary | Pass |
| 12 | Enter `banana` at the menu | A friendly message appears and the menu returns | Printed `Please choose 1, 2, 3, or 4.` and displayed the menu again | Pass |

## Known Limitation

The risk label reflects the answers the owner enters. The program cannot verify whether backups actually run or accounts are configured correctly. Closing the program clears the session results.

## User Test

A classmate completed the checkup and planning flow. They took the full checkup and read their final score and planning summary, but menu wording caused hesitation about whether they were viewing the overall result. They also tried `y` instead of `yes`.

Based on that observation, I changed the checkup answer validation to accept both `y` and `yes`, and both `n` and `no`. I also kept the planning menu label explicit: “View risk level and recommended fixes.”

## AI assistance

ChatGPT’s Codex coding agent helped draft checkup questions and edited the Python program and its CSV data. Codex contributed to the menu, answer validation, category scores, risk labels, and recommended fixes. It ran the program with scripted answers to check those changes. For example, it tested all four yes-or-no combinations for questions 15 and 16 and checked the resulting scores and fixes. It also corrected the question matching and compiled the Test Results table from actual program output.

## Service learning reflection 
The Small Business Cyber Checkup solves the problem of decision paralysis for busy business owners who know they need better digital security but have limited time, budget, and technical expertise. Instead of forcing users to read dense technical manuals, the tool turns everyday operational risks—like losing an inventory spreadsheet or falling for a fake supplier invoice—into 16 straightforward yes-or-no questions. It is built for small business owners, independent shopkeepers, and local managers (like the twelve-person team at Ridgeline Hardware and Supply) who handle their own IT alongside running daily operations and simply need to know which single security fix gives them the biggest protection first.

Working on this tool highlights that non-technical business owners do not think in terms of abstract compliance frameworks; they care about keeping their doors open, protecting their cash flow, and avoiding disruptions that could halt sales. Because they juggle staffing, customer service, and inventory all at once, they need plain-English explanations, clear prioritization, and actionable next steps rather than intimidating jargon. In real-world IT and cybersecurity work, technical controls only succeed when people actually understand and adopt them—translating complex security principles like backups, multi-factor authentication, and phishing verification into practical, ranked recommendations is what bridges the gap between cybersecurity best practices and everyday business survival.
## Service Learning Reflection 
he Problem Solved & Small Business Insights
This tool solves a clear prioritization problem for Ridgeline Hardware and Supply: the owner handles IT alongside running a twelve-person retail store and needs a fast, plain-English way to spot critical gaps—like missing inventory backups or unverified supplier payment requests—without getting lost in technical jargon. Building and testing the 16-question checkup showed that small business owners rarely have dedicated security teams or unlimited budgets, so cybersecurity tools have to meet them where they are by turning broad frameworks into one clear, highest-impact step to tackle first.

Paragraph 2 — Connection to IT & Cybersecurity Work
Working on this project mirrors real-world entry-level IT and cybersecurity consulting, where success depends as much on clear communication and usability as it does on technical accuracy. Structuring weighted risk scoring in Python, validating CSV data to prevent runtime errors, and writing plain-language explanations for concepts like multi-factor authentication reinforced how security analysts translate complex standards—such as CISA's Cyber Essentials—into practical, repeatable habits that non-technical staff can actually follow.