"""Clever Stories — Interactive Mad Libs word game."""


def main() -> None:
    print("Please enter the following:\n")

    adjective = input("Adjective: ").strip()
    animal = input("Animal: ").strip()
    verb1 = input("Verb (ending in -ing or action): ").strip()
    exclamation = input("Exclamation: ").strip().capitalize()
    verb2 = input("Second verb: ").strip()
    verb3 = input("Third verb: ").strip()

    print("\nYour story is:\n")
    clever_story = (
        f"The other day, I was really in trouble. It all started when I saw a very\n"
        f"{adjective} {animal} {verb1} down the hallway. \"{exclamation}!\" I yelled. But all\n"
        f"I could think to do was to {verb2} over and over. Miraculously,\n"
        f"that caused it to stop, but not before it tried to {verb3}\n"
        "right in front of my family."
    )
    print(clever_story)


if __name__ == "__main__":
    main()