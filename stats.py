def get_num_words(text: str) -> int:
    """Return the number of words in the given text."""
    return len(text.split())
def count_words(text: str) -> dict[str, int]:
    """
    Takes the text from the book as a string,
    converts it to lowercase,
    and returns a dictionary of word counts.
    """
    words = text.lower().split()
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    return word_counts


def count_characters(text: str) -> dict[str, int]:
    """
    Takes the text from the book as a string,
    converts it to lowercase,
    and returns a dictionary of character counts
    (including spaces and punctuation).
    """
    text = text.lower()
    char_counts = {}
    for char in text:
        char_counts[char] = char_counts.get(char, 0) + 1
    return char_counts
def sort_characters(char_dict: dict[str, int]) -> list[dict[str, int]]:
    """
    Takes a dictionary of character counts and returns
    a sorted list of dictionaries:
    [{"char": "a", "num": 123}, ...]
    Sorted from highest to lowest by count.
    """
    sorted_list = []
    for char, num in char_dict.items():
        sorted_list.append({"char": char, "num": num})

    # Helper function for sorting
    def sort_on(d):
        return d["num"]

    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list