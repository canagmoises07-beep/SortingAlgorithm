import re


def create_unsorted_array(full_name: str) -> list[str]:
    """Extracts unique alphabetic characters from valid (symbol-free) name parts."""
    unsorted_array: list[str] = []
    seen_letters: set[str] = set()

    # Split name into individual parts separated by whitespace
    name_parts = full_name.strip().split()

    for part in name_parts:
        # Exclude any name part that contains symbols (anything outside A-Z / a-z)
        if not re.fullmatch(r"[A-Za-z]+", part):
            continue

        for char in part.upper():
            # Discard duplicate letters
            if char not in seen_letters:
                seen_letters.add(char)
                unsorted_array.append(char)

    return unsorted_array


def insertion_sort_letters(unsorted_array: list[str]) -> list[str]:
    """Sorts a copy of the array in ascending alphabetical order using Insertion Sort."""
    sorted_array = unsorted_array.copy()

    for i in range(1, len(sorted_array)):
        key = sorted_array[i]
        j = i - 1

        # Shift elements greater than key one position to the right
        while j >= 0 and sorted_array[j] > key:
            sorted_array[j + 1] = sorted_array[j]
            j -= 1

        sorted_array[j + 1] = key

    return sorted_array


def main() -> None:
    full_name = "MOISES III RESPICIO CANAG"

    unsorted_array = create_unsorted_array(full_name)
    sorted_array = insertion_sort_letters(unsorted_array)

    print("Full Name:", full_name)
    print("Unsorted Array:", unsorted_array)
    print("Sorted Array:", sorted_array)


if __name__ == "__main__":
    main()