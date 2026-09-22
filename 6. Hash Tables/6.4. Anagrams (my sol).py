"""
HT: Group Anagrams ( ** Interview Question)
You have been given an array of strings, where each string may contain only lowercase English letters. You need to write a function group_anagrams(strings) that groups the anagrams in the array together using a hash table (dictionary). The function should return a list of lists, where each inner list contains a group of anagrams.

For example, if the input array is ["eat", "tea", "tan", "ate", "nat", "bat"], the function should return [["eat","tea","ate"],["tan","nat"],["bat"]] because the first three strings are anagrams of each other, the next two strings are anagrams of each other, and the last string has no anagrams in the input array.

You need to implement the group_anagrams(strings) function and return a list of lists, where each inner list contains a group of anagrams according to the above requirements.
"""

#Solution below: O(n^2.klogk)
# Hence, ignore.

def group_anagrams(wordList):
    
    #Setup dictionary for key: words, 
    #value: letters of that word
    wordDictionary = {}
    
    #Result is the list we will return
    result = []
    
    #Loop through entire list input
    for i, word in enumerate(wordList):
        
        #Get each letter of the word,
        # and put in a list.
        letterList = list(word)
        
        #Sort the list alphabetically
        letterList.sort()
        
        
        #Add the word and it's list of letterList
        # in a dictionary
        wordDictionary[word] = letterList
            
        #print(wordDictionary)
    
    
    #Loop through the new Dictionary
    for key, value in wordDictionary.items():
        
        #Get all words/keys if the values match
        matchingWords = [key    for key, val in wordDictionary.items()     if val == value]
        
        #If the matchingWords list doesn't exist,
        if matchingWords not in result:
            #Add it to the result list.
            result.append(matchingWords)
        
    return result
        
#-----------------------------------------------------------------------#

print("1st set:")
print( group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) )

print("\n2nd set:")
print( group_anagrams(["abc", "cba", "bac", "foo", "bar"]) )

print("\n3rd set:")
print( group_anagrams(["listen", "silent", "triangle", "integral", "garden", "ranged"]) )



"""
    EXPECTED OUTPUT:
    ----------------
    1st set:
    [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]

    2nd set:
    [['abc', 'cba', 'bac'], ['foo'], ['bar']]

    3rd set:
    [['listen', 'silent'], ['triangle', 'integral'], ['garden', 'ranged']]

"""