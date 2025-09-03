import numpy as np


def add_two_integer_lists(a: list[int], b: list[int]) -> None:
    """
    Adds two lists of integers.
    a, b: lists of integers.
    """
    # Adding the lists
    arr = np.array(a) + np.array(b)

    # Returning the array
    print(f"My added array: {arr}")


if __name__ == "__main__":
    add_two_integer_lists([1, 2, 3], [4, 5, 6])


def main() -> None:
    """
    Prints a hello message.
    """
    print("Hello from oop-assignment-0-group-10!")


if __name__ == "__main__":
    main()
