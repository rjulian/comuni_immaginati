import random


def split_by_vowel(word):
    number_vowels = 0
    last_vowel_index = 0
    syllables = []
    print(f"Random Comune: {word}")
    for index, letter in enumerate(word):
        if letter in "aeiou '":
            number_vowels += 1
            if last_vowel_index == 0:
                syllables.append(word[last_vowel_index : index + 1])
            else:
                syllables.append(word[last_vowel_index + 1 : index + 1])
            last_vowel_index = index
    print(f"Syllables: {syllables}")
    return syllables


def main():
    with open("comuni.txt") as comuni_names:
        comuni = comuni_names.read().splitlines()
    rando_comune = random.choice(comuni)
    syllables = split_by_vowel(rando_comune)

    rando_comune2 = random.choice(comuni)
    syllables2 = split_by_vowel(rando_comune2)

    rando_comune3 = random.choice(comuni)
    syllables3 = split_by_vowel(rando_comune3)

    final_comune = [syllables[0], syllables2[1]] + syllables3[1:]

    print(f"Gen'd comune: {''.join(final_comune)}")


if __name__ == "__main__":
    main()
