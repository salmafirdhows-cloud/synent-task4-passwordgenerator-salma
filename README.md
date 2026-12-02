# 🔐 Password Generator

A Python-based Password Generator that creates random, customizable passwords based on user preferences. It allows users to select character types, specify password length, generate multiple passwords, check password strength, copy passwords to the clipboard, and optionally save them to a local text file.

## 🚀 Features

- **Custom Password Length:** Generate passwords between 4 and 128 characters.
- **Character Selection:** Choose from:
  - Uppercase letters (A–Z)
  - Lowercase letters (a–z)
  - Numbers (0–9)
  - Special characters (!@#$...)
- **Multiple Password Generation:** Generate up to 50 passwords in one session.
- **Password Strength Indicator:** Displays a basic strength estimate (Weak, Medium, or Strong).
- **Clipboard Support:** Copy generated passwords directly to the clipboard.
- **Save Passwords:** Optionally save generated passwords to a local text file.
- **Input Validation:** Handles invalid inputs and incorrect selections.
- **Interactive CLI:** Simple, user-friendly terminal interface.

## 🛠️ Technologies Used

- Python 3
- `random` – Random character selection and shuffling.
- `string` – Predefined character sets.
- `pyperclip` – Optional clipboard functionality.

## 📁 Project Structure

```text
PasswordGenerator/
│
├── password_generator.py
├── passwords.txt          # Created when passwords are saved
└── README.md
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate to the project directory**

```bash
cd PasswordGenerator
```

**3. Install the optional clipboard dependency**

```bash
pip install pyperclip
```

**4. Run the application**

```bash
python password_generator.py
```

## 💻 How to Use

1. Run the Python script.
2. Enter your desired password length.
3. Select the character categories you want to include.
4. Specify how many passwords to generate.
5. View the generated passwords and their strength estimates.
6. Choose whether to copy or save the passwords.
7. Generate another set or exit the application.

## 🔍 Example Output

```text
==================================================
          PASSWORD GENERATOR
==================================================
Create strong and customizable passwords!
==================================================

Enter password length (minimum 4): 12

Choose character types:
1. Uppercase letters (A-Z)
2. Lowercase letters (a-z)
3. Numbers (0-9)
4. Special characters (!@#$...)

Enter your choices: 1,2,3,4

How many passwords do you want? 2

==================================================
             GENERATED PASSWORDS
==================================================

Password 1: A7@kP2!mQ9#x
Strength: STRONG

Password 2: z4$N8&bT2!wP
Strength: STRONG
```

*Example passwords are illustrative; actual results will vary.*

## 🔒 Security Note

This project uses Python's `random` module for password generation as part of the learning exercise. The generated strength rating is a basic estimate, not a formal security assessment.

For production applications that generate real passwords, Python's `secrets` module is recommended because it is designed for cryptographically secure random generation.

Passwords saved to `passwords.txt` are stored in plain text. Avoid saving sensitive passwords on shared or untrusted devices.

## 🎯 Learning Outcomes

Through this project, I practiced:

- Python functions and modular programming.
- Loops and conditional statements.
- Exception handling and input validation.
- Working with built-in Python modules.
- File handling.
- Installing and using external libraries.
- Building interactive command-line applications.

## 👩‍💻 Author

**Developed as part of a Python Internship Project.**