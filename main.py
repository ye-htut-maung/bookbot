from stats import get_num_words, get_num_characters_dict, get_sorted_dict
import sys


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def get_file_path():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    return sys.argv[1]



def main():
    filepath = get_file_path()
    book = get_book_text(filepath)
    num_words = get_num_words(book)
    char_dict = get_num_characters_dict(book)
    sorted_dict_list = get_sorted_dict(char_dict)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sorted_dict_list:
        if i["char"].isalpha():
            print(f"{i["char"]}: {i["num"]}")




main()