import sys
from stats import count_words, number_of_characters, sorted_characters

def get_book_text(file_path):
    with open(file_path, encoding="utf-8") as file:
        return file.read()



def main():
    if sys.argv and len(sys.argv) > 1:
        book_path = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(book_path)
    num_words = count_words(book_text)
    char_count = number_of_characters(book_text)
    sorted_chars = sorted_characters(book_text)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("------- Character Count --------")
    for char, count in sorted_chars.items():
        print(f"{char}: {count}")

# This actually runs main() when you execute the file
if __name__ == "__main__":
    main()
