def get_book_text(filepath):
    """Read a text file and return its contents as a string."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def get_num_words(text):
    """Return the number of words in the given text."""
    words = text.split()
    return len(words)


def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    print(f"Found {num_words} total words")


if __name__ == "__main__":
    main()

