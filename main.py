"""A module to generate a random comune in Piemonte that doesn't exist."""

import random


def split_by_vowel(word: str) -> list:
    """Dedicated about 10 minutes looking to splitting syllables in Italian, no dice.
    We will have to settle by just splitting by vowel.
    """
    number_vowels = 0
    last_vowel_index = 0
    syllables = []
    for index, letter in enumerate(word):
        if letter in "aeiou '":
            number_vowels += 1
            if last_vowel_index == 0:
                syllables.append(word[last_vowel_index : index + 1])
            else:
                syllables.append(word[last_vowel_index + 1 : index + 1])
            last_vowel_index = index
    return syllables


def generate_random_comune(comuni: list, number_of_comuni: int = 5) -> None:
    """Take three comuni and combine them crudely."""
    comuni_mapping = {}
    final_comune = []
    output_string = ""
    for time in range(number_of_comuni):
        rando_comune = random.choice(comuni)
        output_string += f"{rando_comune} "
        comuni_mapping[rando_comune] = split_by_vowel(rando_comune)
        if time == number_of_comuni - 1:
            output_string += "= "
            if len(comuni_mapping[rando_comune]) > time:
                final_comune += comuni_mapping[rando_comune][time:]
            else:
                final_comune.append(comuni_mapping[rando_comune][-1])
        else:
            output_string += "+ "
            if len(comuni_mapping[rando_comune]) > time:
                final_comune.append(comuni_mapping[rando_comune][time])
            else:
                final_comune.append(comuni_mapping[rando_comune][-1])
    output_string += "".join(final_comune)
    print(output_string)


def main() -> None:
    """Entrypoint into our application."""
    with open("comuni.txt", encoding="utf-8") as comuni_names:
        comuni = comuni_names.read().splitlines()
    generate_random_comune(comuni)
    generate_random_comune(comuni)
    generate_random_comune(comuni)
    generate_random_comune(comuni)
    generate_random_comune(comuni)


if __name__ == "__main__":
    main()
