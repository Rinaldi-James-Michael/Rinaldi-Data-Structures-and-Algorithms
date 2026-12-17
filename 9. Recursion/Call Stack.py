# Viewing call stacks using VSCode's
# "Run and Debug"

def funcThree():
    print("Three")

def funcTwo():
    funcThree()
    print("Two")

def funcOne():
    funcTwo()
    print("One")

funcOne()