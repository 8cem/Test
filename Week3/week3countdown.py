user_input = int(input("How far are we from the target?  "))
for count in range(user_input, 0, - 1):
    print(f"{count} steps remaining")
print("Target Achieved!")