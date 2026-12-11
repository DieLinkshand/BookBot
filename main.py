import sys
from stats import get_num_words, character_count, chars_to_sorted_list

def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        file_contents = f.read()
        return file_contents
    

def print_report(file_path: str, sorted_list: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(get_book_text(file_path))} total words")
    print("--------- Character Count -------")
    
    for letter_tuple in sorted_list:
        if letter_tuple[0].isalpha():
            print(f"{letter_tuple[0]}: {letter_tuple[1]}")
            
    print("============= END ===============")


def main():
    if len(sys.argv) >= 2:
        file_path = sys.argv[1]
        book_text = get_book_text(file_path)
        sorted_list = chars_to_sorted_list(character_count(book_text))
        
        print_report(file_path, sorted_list)    
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

main()