# Email Extractor (CodeAlpha - Task 3)
import re

# something @ domain . ending
EMAIL = re.compile(
    r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}"
)


def find_emails(text):
    found = {}
    for email in EMAIL.findall(text):
        # lowercase key so the same address isn't saved twice
        found.setdefault(email.lower(), email)
    return list(found.values())


def main():
    filename = input("Text file to read (Enter for input.txt): ").strip()
    if not filename:
        filename = "input.txt"

    try:
        with open(filename, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print("Couldn't read the file:", e)
        return

    emails = find_emails(text)
    if not emails:
        print("No emails found.")
        return

    try:
        with open("emails.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(emails) + "\n")
    except OSError as e:
        print("Couldn't save the file:", e)
        return
    print(f"Found {len(emails)} email(s), saved to emails.txt")


if __name__ == "__main__":
    main()
