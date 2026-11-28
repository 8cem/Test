def climb_ladder(num_remain, num_crossed):
    if num_remain > num_crossed:
        print("Still more steps remaining")
    else:
        print("We are almost done")

climb_ladder(4, 5)
climb_ladder(5, 6)
climb_ladder(9, 7)