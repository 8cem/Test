def sumary(x, y):
    print(f"{x} + {y} = {x + y}")
def extract(x, y):
    print(f"{x} - {y} = {x - y}")
def multiply(x, y):
    print(f"{x} * {y} = {x * y}")
def divide(x, y):
    print(f"{x} / {y} = {x / y}")
while True:
     x = int(input("Enter a number: "))
     y = int(input("Enter another number: "))
     print("S - SUM, E - EXTRACT, M - MULTIPLY, D - DIVIDE")
     choice=input("Choose what to do: S, E, M or D: ").upper()

     if choice not in ["S", "E", "M", "D"]:
      print("Invalid choice! Try again.")
     elif choice == "S":
      sumary(x, y)
     elif choice == "E":
      extract(x, y)
     elif choice == "M":
      multiply(x, y)
     elif choice == "D":
      divide(x,y)
      print()









