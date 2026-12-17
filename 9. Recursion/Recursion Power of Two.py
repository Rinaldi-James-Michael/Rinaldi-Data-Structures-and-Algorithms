# Recursion: Power of Two ( ** LeetCode 231 ** )
# Write the is_power_of_two function.
# It returns True if n is a power of two (1, 2, 4, 8, 16, and so on) and False if it isn't. Use recursion.

# This is LeetCode 231, Power of Two. LeetCode's follow-up asks for a way with no loops and no recursion. Here you use recursion on purpose, to practice it.


# 🎯 What to return

# True or False, not 1 or 0
# n is 1: True. 1 is 2 to the power 0.
# n is odd and not 1: False
# n is even: the same answer as for n // 2
# n is 0 or negative: False



# 💡 Examples

# Example 1
# Input: is_power_of_two(16)
# Output: True
# Explanation: Halving gives 16 -> 8 -> 4 -> 2 -> 1. It reaches 1.



# Example 2
# Input: is_power_of_two(12)
# Output: False
# Explanation: Halving gives 12 -> 6 -> 3. 3 is odd and not 1, so it stops there.



# Example 3
# Input: is_power_of_two(1)
# Output: True
# Explanation: 1 is 2 to the power 0.



# Example 4
# Input: is_power_of_two(0)
# Output: False
# Explanation: 0 isn't a power of two. Halving 0 gives 0 forever, so it needs its own check.



# 📏 Rules

# Use recursion, not a loop. is_power_of_two calls itself with a smaller n.
# Use // to halve, so n stays a whole number.
# O(log n) time. Each call halves n.



# 🧪 What the tests check
# Powers of two (1, 2, 16, 1024, 2 to the power 60), numbers that aren't (3, 6, 12, 1023, 2 to the power 60 plus 2), 0, -1 and -8, that it returns True or False, and that it calls itself: is_power_of_two(16) calls it with 8, 4, 2 and 1.

#----------------------------------------------------#

def is_power_of_two(n):
    
    print(f"n is now {n}")
    
    if (n==1):
        print("1st if")
        return True
        
    if (n%2!=0 or n==0):
        print("2nd if")
        return False
        
    return is_power_of_two(n//2)



print(is_power_of_two(16))
print(is_power_of_two(12))
print(is_power_of_two(1))
print(is_power_of_two(0))



"""
    EXPECTED OUTPUT:
    ----------------
    True
    False
    True
    False

"""