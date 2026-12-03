import re

#problem 1
def word_count(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(word_count("The cat and the hat and THE bat"))
print(word_count(""))


#problem 2
a = ["Yesterday", "Imagine", "Hello", "Imagine"]
b = ["Hello", "Respect", "Yesterday", "Jolene"]

def compare_playlists(a, b):
    a = set(a)
    b = set(b)
    return {
        "both": sorted(a & b),
        "only_a": sorted(a - b),
        "only_b": sorted(b - a),
    }

print(compare_playlists(
    ["Yesterday", "Imagine", "Hello", "Imagine"],
    ["Hello", "Respect", "Yesterday", "Jolene"]
))

def find_phone_numbers(text):
    return re.findall(r"\d{3}-\d{3}-\d{4}", text)