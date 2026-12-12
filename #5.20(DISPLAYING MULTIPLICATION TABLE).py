#5.20 (Display multiplication table)
def display_table(table):
    """Print a 2D list of multiplication results with 1-10 row and column headers."""
    col_width = 4

    # Column headings (1 through 10)
    header = " " * (col_width + 3) + "".join(f"{col:>{col_width}}" for col in range(1, 11))
    print(header)
    print("-" * len(header))

    # Row headings (1 through 10) and table values
    for row_num, row in enumerate(table, start=1):
        values = "".join(f"{value:>{col_width}}" for value in row)
        print(f"{row_num:>{col_width}} | {values}")


# Two-dimensional list containing multiplication results for 1 through 10
multiplication_table = [
    [row * col for col in range(1, 11)]
    for row in range(1, 11)
]

display_table(multiplication_table)