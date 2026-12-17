import re
from collections import Counter


def show(text):
    words = re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text)
    freq = Counter()
    for word in words:
        freq[word.casefold()] += 1

    count = 0
    for part in re.split(r"[.!?]+", text):
        if part.strip():
            count += 1

    print("Words:", len(words))
    print("Characters:", len(text))
    print("Sentences:", count)
    print("Most frequent words:")
    if not words:
        print("None")
    for word, num in freq.most_common(10):
        print(f"{word}: {num}")


def main():
    try:
        path = input("Text file path: ")
    except EOFError:
        print("No path entered.")
        return

    try:
        with open(path, encoding="utf-8-sig", newline="") as file:
            text = file.read()
    except UnicodeDecodeError:
        print("Please use a UTF-8 text file.")
        return
    except (OSError, ValueError) as err:
        print("Cannot read file:", err)
        return

    show(text)


if __name__ == "__main__":
    main()
