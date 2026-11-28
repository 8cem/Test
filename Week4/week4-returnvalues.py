
def sum_weights(w_char,w_inv):
    total_weight = w_char + w_inv
    return total_weight
def calc_avg_weights(w_char,w_inv):
    total_weight = sum_weights(w_char, w_inv)
    average_weight = total_weight / 2
    return average_weight
def run():
    print("What is the weight of the person?")
    w_char = int(input())
    print("What is the weight of their inventory?")
    w_inv = int(input())

    user_promp = (input("what would you like to do? sum/avg: "))
    if user_promp == "sum":
        print(f"The sum of the weights is {sum_weights(w_char,w_inv)}")
    elif user_promp == "avg":
        print(f"The average of the weights is {calc_avg_weights(w_char,w_inv)}")
    else:
        print("Invalid input!!!")
run()
