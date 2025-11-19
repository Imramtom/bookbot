# main.py
import sys
from collections import defaultdict

def main():
    # Ensure exactly one argument (the path to the book) is provided
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    try:
        text = read_book(book_path)
    except FileNotFoundError:
        print(f"Error: file not found: {book_path}")
        sys.exit(1)
    except OSError as e:
        print(f"Error reading '{book_path}': {e}")
        sys.exit(1)

    word_count = count_words(text)
    letter_counts = count_letters(text)

    print_report(book_path, word_count, letter_counts)

def read_book(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def count_words(text):
    # Simple whitespace-based word count is fine for this project
    return len(text.split())

def count_letters(text):
    counts = defaultdict(int)
    for ch in text.lower():
        if ch.isalpha():
            counts[ch] += 1
    return dict(counts)

def print_report(path, word_count, letter_counts):
    print(f"--- Begin report of {path} ---")
    print(f"{word_count} words found in the document\n")
    # Print as "<letter>: <count>" so tests can match e: 44538, t: 29493, etc.
    for letter, count in sorted(letter_counts.items(), key=lambda kv: kv[1], reverse=True):
        print(f"{letter}: {count}")
    print("--- End report ---")

if __name__ == "__main__":
    main()