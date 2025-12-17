import sys
from stats import num_words, count_characters, sort_characters


def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def main():
    # 1. Check CLI arguments
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    # 2. Get filepath from CLI
    book_path = sys.argv[1]

    # 3. Read the book
    text = get_book_text(book_path)

    # 4. Process stats
    word_count = num_words(text)
    charac_counts = count_characters(text)
    sort_charac = sort_characters(charac_counts)

    # 5. Print report
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print("Found", word_count, "total words")
    print("--------- Character Count -------")

    for item in sort_charac:
        char = item["char"]
        count = item["num"]

        if not char.isalpha():
            continue

        print(char + ": " + str(count))

    print("============= END ===============")


main()