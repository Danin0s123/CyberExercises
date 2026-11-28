def my_hash(text):
    total = 0
    for i, ch in enumerate(text):
        total += ord(ch) * (i + 1)
    return total

def same_hash(a, b):
    return my_hash(a) == my_hash(b)

print(same_hash("abc", "abc"))
print(same_hash("abc", "abd"))