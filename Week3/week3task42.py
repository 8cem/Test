word = str(input("What word do you see: "))

print("Display index positions of each word:")
for index in range(0, len(word), 1):
    print(f"Index{index}: {word[index]}")

print("Done!")

