apples = int(input("How many apples should i remove: "))
count_apples = 0
while count_apples < apples:
    count_apples = count_apples + 1
    print("Removed apple", count_apples, end=". ")
    print("Done!")
print(f"You have removed {count_apples} apples.")

