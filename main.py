from stats import get_num_words, count_character_appearances, get_char_list
import sys
def get_book_text(filepath):
    with open(filepath) as f:
    # do something with f (the file) here
    # f is a file object
        file_contents = f.read()
    return file_contents



def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    content = get_book_text(book_path)
    num_words = get_num_words(content)
    char_count = count_character_appearances(content)
    char_list = get_char_list(char_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    for item in char_list:
        if item['char'].isalpha():  # Print only alphabetic characters
            print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

main()