#Pseudocode below

def open_gift_box():
    if ball:
        return ball
        # print("This print statement will never be " \
        # "executed because the function returns before " \
        # "it can be reached. And it will cause a " \
        # "stack overflow")
    open_gift_box()