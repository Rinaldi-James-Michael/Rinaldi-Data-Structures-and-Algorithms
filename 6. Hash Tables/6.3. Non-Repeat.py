"""
HT: First Non-Repeating Character ( ** Interview Question)
You have been given a string of lowercase letters.

Write a function called first_non_repeating_char(string) 
that finds the first non-repeating character in the given 
string using a hash table (dictionary). If there is no non-repeating 
character in the string, the function should return None.

For example, if the input string is "leetcode", the function 
should return "l" because "l" is the first character that appears 
only once in the string. Similarly, if the input string is "hello", 
the function should return "h" because "h" is the first 
non-repeating character in the string.
"""

def first_non_repeating_char(stringInput):
    
    #Convert the word into a list/array of letters
    stringList = list(stringInput)
    #print(stringList)
    
    #Setup a dictionary to count number of repeating letters
    dictionaryCount = {}
    
    #Loop through each letter in the word
    for letter in stringList:
        
        # This sets up letter as key, and count as value.
        
        # Left side: Set the letter as key.
        # Right side: Set up the count. Get the value (count) by providing the 
        # key (letter), 0 by default...
        # and incrememnt count by 1, since count cannot be 0.
        dictionaryCount[letter] = (dictionaryCount.get(letter,0)) + 1 
        
    #Loop through the created dictionary using .items()
    for letter, count in dictionaryCount.items():
        #If letter was not repeated, value will be only be 1.
        if count == 1:
            return letter
    
    #If all letters repeated.
    return None


print( first_non_repeating_char('leetcode') )

print( first_non_repeating_char('hello') )

print( first_non_repeating_char('aabbcc') )



"""
    EXPECTED OUTPUT:
    ----------------
    l
    h
    None

"""