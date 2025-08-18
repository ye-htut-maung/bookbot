def get_num_words(book):
    words = book.split()
    return len(words)

def get_num_characters_dict(book):
    book = book.lower()
    char_dict = dict()

    for i in book:
        if i in char_dict:
            char_dict[i] += 1
        else:
            char_dict[i] = 1

    return char_dict

def sort_on(items):
    return items["num"]

def get_sorted_dict(char_dict):
    dict_list = []
    for key, value in char_dict.items():
        dict_list.append({"char" : key, "num": value})

    dict_list.sort(reverse = True, key = sort_on)

    return dict_list