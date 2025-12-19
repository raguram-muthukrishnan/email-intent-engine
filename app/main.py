from app.pipeline.analyzer import analyze_emails
from pathlib import Path


def load_sample_emails(file_path: str) -> list[str]:
    """
    Load email texts from sample_emails.txt
    - Ignores comments (# ...)
    - Ignores empty lines
    """
    emails = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("#"):
                continue
            emails.append(line)

    return emails


def pretty_print_results(emails, results):
    print("\n========== BATCH REVIEW RESULTS ==========\n")

    for idx, (email, result) in enumerate(zip(emails, results), start=1):
        print(f"EMAIL #{idx}")
        print(f"Text      : {email}")
        print(f"Sentiment : {result['sentiment']}")
        print(f"Intent    : {result['intent']}")
        print(f"Confidence: {result['confidence']}")
        print(f"Action    : {result['recommended_action']}")
        print("-" * 45)

    print(f"\nTotal emails processed: {len(results)}")
    print("=========================================\n")


if __name__ == "__main__":
    SAMPLE_FILE = Path("tests/sample_text.txt")

    if not SAMPLE_FILE.exists():
        raise FileNotFoundError("sample_text.txt not found in tests/ directory")

    emails = load_sample_emails(SAMPLE_FILE)
    results = analyze_emails(emails)
    pretty_print_results(emails, results)
