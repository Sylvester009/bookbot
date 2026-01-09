def count_words(book_text):
    words = book_text.split()
    return len(words)

def number_of_characters(book_text):
    character_list = {}
    for character in book_text.lower():
        if character.isalpha():
            if character in character_list:
                character_list[character] += 1
            else:
                character_list[character] = 1
    return character_list

def sorted_characters(book_text):
    character_list = number_of_characters(book_text)
    sorted_char_list = dict(sorted(character_list.items(), key=lambda item: item[1], reverse=True))
    return sorted_char_list