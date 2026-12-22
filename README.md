# Password Manager

A simple command-line password manager written in Python.

**Author:** Magnetar15 · **Version:** 1.01

## About this project

I am learning Python, and this script is one of my practice projects. I built it to practise functions, loops, conditions, lists, dictionaries, input validation, error handling and working with JSON files.

> **Warning:** this is a learning project. Passwords are stored in **plain text** in `data.json`, so do not use it for real passwords.

## Features

- Add an account (username, password, email, category)
- List all accounts and view the password of a selected one
- Search by email, username or ID
- Delete an account, with confirmation
- Change an account password
- Filter accounts by category: Game, Email, App, Mobile App, Mobile Game, Other
- Delete all data
- Save to `data.json` and quit

## How to run

You need Python 3. No external packages are required.

```bash
python password_manager.py
```

Changes are written to disk only when you choose `0. Save & Quit`.

## Modules

| Module | Used for |
|---|---|
| `sys` | `sys.exit()` closes the program |
| `json` | `json.load()` and `json.dump()` read and write the data |
| `random` | `random.randint()` generates a 7-digit account ID |

## Functions

| Function | What it does |
|---|---|
| `main_menu()` | Shows the menu and calls the other functions |
| `add_account()` | Asks for the details, validates them and stores a new account |
| `see_accounts()` | Lists accounts and shows the selected one with its password |
| `search_account()` | Searches by email, username or ID |
| `delete_account()` | Deletes an account by ID after confirmation |
| `change_password()` | Sets a new password (6 to 35 characters) |
| `filter_accounts()` | Shows the accounts in one category |
| `delete_all_data()` | Empties all the lists |
| `save_and_quit()` | Saves the data to `data.json` and exits |

## Variables

| Variable | Meaning |
|---|---|
| `TITLE`, `AUTHOR`, `VERSION` | Constants shown at startup |
| `user` | Global dictionary holding five lists: `username`, `password`, `email`, `category`, `ID` |
| `temp_username`, `temp_password`, `temp_email`, `temp_category`, `temp_id` | Temporary values used while working with an account |
| `email_check_1`, `email_check_2` | Flags: the email contains `@` and `.` |
| `select`, `option`, `choice` | The user's menu selections and answers |
| `acc_id` | The ID typed by the user |
| `x`, `nr` | Counters and list positions |

The same position in each list belongs to the same account.

## Built-in functions and methods

- **Functions:** `print()`, `input()`, `int()`, `len()`, `open()`, `enumerate()`, `zip()`, `sorted()`
- **String methods:** `.strip()`, `.lower()`, `.isspace()`, `.count()`
- **List methods:** `.append()`, `.pop()`
- **File method:** `.close()`

## Concepts practised

- `while` and `for` loops with `break`, `continue` and `return`
- `if` / `elif` / `else`
- `try` / `except` for `ValueError` and `FileNotFoundError`
- f-strings, `lambda`, `global`, the `with` statement
- `if __name__ == "__main__":`

## Possible improvements

- Encrypt or protect the stored passwords
- Store each account as its own dictionary instead of using five parallel lists
- Ask for confirmation before deleting all data
- Apply the 35-character password limit when adding an account too
- Remove repeated code in `filter_accounts()`
