def factorial(n, depth=0):

    #Indendation for better visualization of recursion depth
    indent = "    " * depth
    print(f"{indent}factorial({n}) called")

    #End case / Base case where factorial of 1 is 1
    if n == 1:
        print(f"{indent}Base case reached: factorial(1) returns 1")
        return 1

    #Else

    # Recursive case where factorial of n is n * factorial(n-1)
    print(f"{indent}Needs {n} * factorial({n-1}), going deeper...")
    sub_result = factorial(n - 1, depth + 1)   # called only once
    
    result = n * sub_result
    # Print the result of the recursive call and the final result
    print(f"{indent}Back in factorial({n}): {n} * {sub_result} = {result}")
    return result


print(f"Factorial is {factorial(5)}")