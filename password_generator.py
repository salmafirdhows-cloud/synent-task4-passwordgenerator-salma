import random
import string

# Character categories
CHARACTER_SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "symbols": string.punctuation
}


def display_banner():
    print("\n" + "=" * 50)
    print("          PASSWORD GENERATOR")
    print("=" * 50)
    print("Create strong and customizable passwords!")
    print("=" * 50)


def get_password_options():
    # Get password length
    while True:
        try:
            length = int(input("\nEnter password length (minimum 4): "))

            if length < 4:
                print("Password length must be at least 4.")
            elif length > 128:
                print("Password length cannot exceed 128.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    # Select character categories
    print("\nChoose character types:")
    print("1. Uppercase letters (A-Z)")
    print("2. Lowercase letters (a-z)")
    print("3. Numbers (0-9)")
    print("4. Special characters (!@#$...)")

    while True:
        choices = input(
            "\nEnter your choices separated by commas (e.g. 1,2,3,4): "
        )

        selected_sets = []

        choice_map = {
            "1": "uppercase",
            "2": "lowercase",
            "3": "numbers",
            "4": "symbols"
        }

        selected_choices = choices.replace(" ", "").split(",")

        if not selected_choices or any(
            choice not in choice_map for choice in selected_choices
        ):
            print("Invalid selection. Choose only 1, 2, 3, or 4.")
            continue

        # Remove duplicate selections
        selected_choices = list(dict.fromkeys(selected_choices))

        for choice in selected_choices:
            selected_sets.append(
                CHARACTER_SETS[choice_map[choice]]
            )

        if length < len(selected_sets):
            print(
                f"Your password needs at least {len(selected_sets)} "
                "characters for the selected categories."
            )
            continue

        break

    return length, selected_sets


def generate_password(length, character_sets):
    password = []

    # Guarantee at least one character from each selected category
    for characters in character_sets:
        password.append(random.choice(characters))

    # Combine all selected character categories
    all_characters = "".join(character_sets)

    # Fill the remaining password length
    remaining_length = length - len(password)

    for _ in range(remaining_length):
        password.append(random.choice(all_characters))

    # Shuffle to make the character positions unpredictable
    random.shuffle(password)

    return "".join(password)


def check_password_strength(password, selected_sets):
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if len(selected_sets) >= 2:
        score += 1

    if len(selected_sets) >= 3:
        score += 1

    if len(selected_sets) == 4 and len(password) >= 16:
        score += 1

    if score <= 2:
        return "WEAK"

    elif score <= 3:
        return "MEDIUM"

    else:
        return "STRONG"


def generate_multiple_passwords(length, character_sets, count):
    passwords = []

    for _ in range(count):
        password = generate_password(length, character_sets)
        passwords.append(password)

    return passwords


def copy_to_clipboard(password):
    try:
        import pyperclip

        pyperclip.copy(password)
        print("\nPassword copied to clipboard!")

    except ImportError:
        print("\nClipboard feature requires pyperclip.")
        print("Install it using: pip install pyperclip")

    except Exception as error:
        print(f"\nCould not copy password: {error}")


def save_passwords(passwords):
    try:
        with open("passwords.txt", "a", encoding="utf-8") as file:
            for password in passwords:
                file.write(password + "\n")

        print("\nPasswords saved to passwords.txt")

    except OSError as error:
        print(f"\nCould not save passwords: {error}")


def main():
    display_banner()

    while True:
        length, character_sets = get_password_options()

        # Number of passwords
        while True:
            try:
                count = int(input("\nHow many passwords do you want? "))

                if count < 1:
                    print("Please generate at least one password.")
                elif count > 50:
                    print("You can generate a maximum of 50 passwords at once.")
                else:
                    break

            except ValueError:
                print("Please enter a valid number.")

        # Generate passwords
        passwords = generate_multiple_passwords(
            length,
            character_sets,
            count
        )

        print("\n" + "=" * 50)
        print("             GENERATED PASSWORDS")
        print("=" * 50)

        for index, password in enumerate(passwords, start=1):
            strength = check_password_strength(
                password,
                character_sets
            )

            print(f"\nPassword {index}: {password}")
            print(f"Strength: {strength}")

        print("\n" + "=" * 50)

        # Optional clipboard operation
        if count == 1:
            copy_choice = input(
                "\nCopy password to clipboard? (y/n): "
            ).lower()

            if copy_choice == "y":
                copy_to_clipboard(passwords[0])

        # Optional file saving
        save_choice = input(
            "\nSave passwords to a text file? (y/n): "
        ).lower()

        if save_choice == "y":
            print(
                "Warning: The file stores passwords in plain text. "
                "Only save them on a trusted device."
            )
            confirm = input("Continue saving? (y/n): ").lower()

            if confirm == "y":
                save_passwords(passwords)

        # Generate again?
        again = input(
            "\nWould you like to generate more passwords? (y/n): "
        ).lower()

        if again != "y":
            print("\nThank you for using Password Generator!")
            print("Stay safe online!")
            break


if __name__ == "__main__":
    main()
