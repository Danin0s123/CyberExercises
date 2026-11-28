hit_ten = False

def add(a, b):
    global hit_ten
    if hit_ten:
        return 10
    total = a + b
    if total == 10:
        hit_ten = True
        return 10
    return total

print(add(2, 3))
print(add(7, 3))
print(add(1, 1))