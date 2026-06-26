def print_square_values(start, end):
    """Print square values for numbers in the range [start, end],
    then filter and print odd and even squares."""
    squares = [num * num for num in range(start, end + 1)]

    even_squares = [value for value in squares if value % 2 == 0]
    odd_squares = [value for value in squares if value % 2 != 0]

    print(f"Square values from {start} to {end}: {squares}")
    print(f"Even square values: {even_squares}")
    print(f"Odd square values: {odd_squares}")


if __name__ == "__main__":
    # Example usage
    print_square_values(1, 10)
