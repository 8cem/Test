def cross_b(distance):
    for step in range(distance):
        print("Crossed step")
    if distance > 5:
        print("The bridge is collapsing")
    else:
        print("Too far!")
cross_b(5)
