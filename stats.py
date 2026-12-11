def get_num_words(book_text: str) -> int:
    words = book_text.split()
    return len(words)


def character_count(book_text: str) -> dict[str, int]:
    char_dict = {}
   
    for letter in book_text.lower():
        if letter in char_dict:
            char_dict[letter] += 1
        else:
            char_dict[letter] = 1
            
    return char_dict


def sort_on(character_tuple: tuple[str, int]) -> int:
    return character_tuple[1]


def chars_to_sorted_list(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    sorted_list = []
    
    for key in char_dict.keys():
        sorted_list.append((key, char_dict[key]))
        
    sorted_list = sorted(sorted_list, reverse=True, key=sort_on)
    
    return sorted_list