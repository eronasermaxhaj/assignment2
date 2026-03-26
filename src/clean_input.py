values = ["30", "45", "invalid", "100", "", "75"]

def get_cleaned_integers(data):
    # .isdigit() to check if the string contains only digits (0-9).
    # Returns False for empty strings or letters.
    return [int(val) for val in data if val.isdigit()]

cleaned_list = get_cleaned_integers(values)
print(cleaned_list)