def remove_odds(numbers):
    # Returns a new list containing only even numbers
    return [num for num in numbers if num % 2 == 0]


# Main program for testing
if __name__ == "__main__":
    original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    cut_down_list = remove_odds(original_list)

    print(f"Original list: {original_list}")
    print(f"List with odds removed: {cut_down_list}")
