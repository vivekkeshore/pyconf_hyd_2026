import random

words = ["apple", "blackberry", "raspberry", "orange", "tangerine"] * 1000

for filename in ["file1.txt", "file2.txt"]:
    with open(filename, "w") as f:
        for _ in range(1000000):
            f.write(f"{random.choice(words)} ")
