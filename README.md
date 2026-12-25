# CodeAlpha_tasks
# CodeAlpha Python Programming Internship

Three Python projects completed for the CodeAlpha internship, December 2026.

**Chandan** · B.Tech AI & DS, 3rd Year · Sairam Engineering College

## Projects

| Task | Project | Concepts |
|---|---|---|
| 2 | Stock Portfolio Tracker | Dictionaries, loops, functions, CSV files |
| 3 | Email Extractor | Regular expressions, file handling |
| 4 | Basic Chatbot | `if-elif`, functions, loops, string handling |

## Task 2: Stock Portfolio Tracker

Calculates the value of your stock holdings using fixed prices for five stocks.

- Shows the value of each stock and the total investment
- Rejects unknown stock names and invalid quantities
- Adds up quantities when the same stock is entered twice
- Optionally saves the result to `portfolio.csv`

```bash
python Task2_Stock_Portfolio_Tracker/stock_tracker.py
```

## Task 3: Email Extractor

Reads a `.txt` file and saves the email addresses it finds to `emails.txt`.

- Uses `input.txt` if you press Enter without typing a file name
- Removes duplicates, ignoring capital letters, and keeps the original order
- Shows a message if the file cannot be read or has no addresses

```bash
python Task3_Task_Automation/email_extractor.py
```

## Task 4: Basic Chatbot

A rule-based chatbot that replies to common messages.

- Ignores capital letters, punctuation and extra spaces
- Type `help` to see the supported messages
- Type `bye` or `goodbye` to exit

```bash
python Task4_Basic_Chatbot/chatbot.py
```

## Requirements

Python 3. No extra libraries are needed. Run the commands from the repository's main folder.

## Limitations and future work

- **Stock tracker:** prices are fixed. Live prices and profit or loss tracking could be added.
- **Email extractor:** it checks only the format of an address. Support for folders, PDF and Word files could be added.
- **Chatbot:** it knows only its written rules. Keyword matching or a language processing library could improve it.
