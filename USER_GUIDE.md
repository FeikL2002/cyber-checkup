The Small Business Cyber Checkup is a command-line tool designed to help the owner of Ridgeline Hardware and Supply assess their cybersecurity posture through 16 yes-or-no questions. It calculates a percentage score to classify the business into low, moderate, or high risk and prioritizes recommended security fixes based on point value.

How to Run It
Download the code: Open the client-version branch on GitHub, choose Code → Download ZIP and extract it, or clone the repository. Make sure app.py and questions.csv stay in the same folder.

Open a terminal: Navigate to the extracted project folder in your terminal (or use the integrated terminal in Codespaces). Ensure Python 3 is installed.

Start the program: Run python3 app.py on macOS/Linux, or py app.py on Windows (no third-party packages are required; it uses only the Python standard library).

Navigate the prompts: Enter a menu number (1–4) and press Return. Pressing Return on a blank line at a follow-up prompt returns you to the main menu, and entering 4 quits the program.

Menu Options
Based on the repository's test cases and menu flow, the four menu options work as follows:

Option 1 — Take the Security Checkup

What it does: Walks you through all 16 yes-or-no security questions across categories like backups, software updates, multi-factor authentication (MFA), shared accounts, and phishing.

Example: Enter 1 at the menu, then answer yes or no to each prompt (if you press Return or type something invalid like maybe, it will repeat the question until you give a valid yes/no answer).

Example question asked by the tool: "Do you have automatic backups set up for your inventory file?"

Option 2 — Ask a Security Question / Look Up Fixes

What it does: Lets you ask plain-English questions about cybersecurity terms, specific categories, or which fixes to prioritize first.

Example: Enter 2 at the menu and type a topic or question. If you ask for priority fixes before completing Option 1, it will prompt you to take the checkup first.

Example questions you can ask:

"What does multi-factor authentication mean?" (or "What is MFA?")

"What should I fix first?"

"Tell me about phishing" or "Show software update fixes"

Option 3 — View Checkup Summary & Risk Level

What it does: Displays your earned points out of possible points, overall percentage, risk level (Low: 75%+, Moderate: 50% to below 75%, High: below 50%), and missed fixes sorted from highest point value to lowest. (If you haven't taken the checkup yet, it instructs you to choose Option 1 first.)

Example: After answering no only to automatic backups in Option 1, entering 3 outputs: Risk level: Low, a score of 15/16, and Your first step: Set up a regular backup schedule for your inventory file.

Example question/prompt: Choose 3 after taking the checkup to check: "What is the store's risk level and what action should we take first?"

Option 4 — Quit

What it does: Exits the program and clears the current session's results.

Example: Enter 4 at the main menu and press Return to close the tool.

(Note: The latest commit on master also references room planning features—such as checking computer shortages for a given room and student count—which are accessible via the menu/prompts in app.py.)

How to Update questions.csv
Open questions.csv in a spreadsheet editor (such as Excel, Google Sheets, or LibreOffice Calc) or a plain-text editor.

Edit, add, or remove rows while keeping the exact column headers intact:

Question (the yes-or-no prompt)

Category (e.g., Backups, Software updates, Phishing)

Points (must be a positive whole number of at least 1)

Suggested fix (the action shown when the user answers "no")

Save the file in UTF-8 CSV format in the exact same folder as app.py. (Note: Ties in point values are displayed in the order the questions appear in questions.csv.)

What It Can't Do & Troubleshooting
Limitations
No live system verification: The risk score relies entirely on self-reported answers; the tool cannot inspect your computers to verify whether backups actually run or accounts are properly configured.

No saved history: Closing or quitting the program clears all session scores and answers.

Limited Q&A scope: It only answers supported security topics and checkup questions—general questions (like "What time does the store open?") will trigger a fallback message with supported examples.

What to Do If Something Breaks
Cannot find questions.csv error on startup: Make sure questions.csv hasn't been renamed or moved, and verify that it sits in the exact same folder as app.py.

Use a whole number for points on line X or Use at least 1 point on line X error: Open questions.csv, go to the line number mentioned in the error, and replace any text (like "two"), decimals, zero, or negative numbers in the points column with a positive whole number (1 or greater).

Menu or question input rejected (Please choose a number from 1 to 4): The program only accepts numbers 1–4 at the main menu and yes/no during the checkup. Re-enter a valid option when prompted.

Outdated scores showing after retaking the checkup: Re-running Option 1 automatically overwrites your previous session's score and clears old fixes; if the terminal feels stuck, press 4 (or Ctrl+C) to exit and restart app.py.