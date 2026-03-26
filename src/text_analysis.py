text = "Python is simple and powerful because python is widely used"

def word_count(input_string):
    words = input_string.lower().split()
    counts = {}
    
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts

print(word_count(text))