"""A module to generate a random comune in Piemonte that doesn't exist."""
import random


def split_by_vowel(word: str) -> list:
    """Dedicated about 10 minutes looking to splitting syllables in Italian, no dice.
    We will have to settle by just splitting by vowel.
    """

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


def generate_random_comune(comuni: list) -> None:
    """Take three comuni and combine them crudely."""
    rando_comune = random.choice(comuni)
    syllables = split_by_vowel(rando_comune)

    rando_comune2 = random.choice(comuni)
    syllables2 = split_by_vowel(rando_comune2)

    rando_comune3 = random.choice(comuni)
    syllables3 = split_by_vowel(rando_comune3)

    final_comune = [syllables[0], syllables2[1], *syllables3[2:]]

    print(f"Gen'd comune: {''.join(final_comune)}")


def main() -> None:
    """Entrypoint into our application."""
    with open("comuni.txt", encoding="utf-8") as comuni_names:
        comuni = comuni_names.read().splitlines()
    generate_random_comune(comuni)


if __name__ == "__main__":
    main()
