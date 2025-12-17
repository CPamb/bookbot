def num_words(text):
    words = text.split()
    return len(words)


def count_characters(text):
    text = text.lower()
    character_count = {}

    for char in text:
        if char in character_count:
            character_count[char] += 1
        else:
            character_count[char] = 1

    return character_count


def sort_on(item):
    return item["num"]


def sort_characters(character_count):
    characters = []

    for char in character_count:
        characters.append({
            "char": char,
            "num": character_count[char]
        })

    characters.sort(reverse=True, key=sort_on)
    return characters