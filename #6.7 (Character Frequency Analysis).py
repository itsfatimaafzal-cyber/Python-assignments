#6.7 (Character Frequency Analysis)
def analyze_frequency(text):
    """Return a dictionary of letter frequencies ignoring case and spaces."""
    frequencies = {}

    for char in text.lower():
        if char.isalpha():
            frequencies[char] = frequencies.get(char, 0) + 1

    return frequencies


def display_frequency_table(frequencies):
    """Display a two-column table of letters and their frequencies."""
    print(f"{'Letter':<8} {'Frequency':>9}")
    print("-" * 18)

    for letter in sorted(frequencies):
        print(f"{letter:<8} {frequencies[letter]:>9}")


sample_text = input("Enter text to analyze: ")
letter_counts = analyze_frequency(sample_text)
display_frequency_table(letter_counts)