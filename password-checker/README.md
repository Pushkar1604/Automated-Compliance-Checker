Password Strength Checker
------------------------
Scores passwords using zxcvbn (recommended). Falls back to local heuristic if zxcvbn not present.

Install:
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt

Usage:
  python password_checker.py
  python password_checker.py -p "MyP@ssw0rd!"
  python password_checker.py -f passwords.txt

Notes:
 - Do not pass sensitive passwords on shared shells; prefer interactive prompt.
