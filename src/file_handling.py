def analyze_file(test_file):
    try:
        with open(test_file, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            
            # 1. Handle Empty File
            if not lines:
                return "The file is empty."

            # 2. Find total number of words
            # We join all lines and split to get a flat list of words
            all_text = "".join(lines)
            word_count = len(all_text.split())

            # 3. Find the shortest line
            shortest_line = min(lines, key=lambda l: len(l.strip())).strip()

            return {
                "total_words": word_count,
                "shortest_line": shortest_line if shortest_line else "[Blank Line]"
            }

    except FileNotFoundError:
        return f"Error: The file at '{test_file}' was not found."
    except Exception as e:
        return f"An unexpected error occurred: {e}"

result = analyze_file("data/test_file.txt")
print(result)