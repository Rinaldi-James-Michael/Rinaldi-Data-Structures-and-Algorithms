def find_duplicates(listInput):
    
    resultDict = {}
    
    #Loop through entire list
    for i, listValue in enumerate(listInput):
        
        #Delete value at the index
        del listInput[i]
        
        #Create a temporary dictionary out of the new list
        #listDictionary = dict(enumerate(list))
        listDictionary = dict.fromkeys(listInput,True)
        
        #Get the same deleted value from the dictionary
        duplicate = listDictionary.get(listValue)
        
        #If the duplicate returns True,
        # record the value
        if duplicate:
            resultDict[listValue] = True
        
    #Return result list
    result = list(resultDict.keys())
    return result


print ( find_duplicates([1, 2, 3, 4, 5]) )
print ( find_duplicates([1, 1, 2, 2, 3]) )
print ( find_duplicates([1, 1, 1, 1, 1]) )
print ( find_duplicates([1, 2, 3, 3, 3, 4, 4, 5]) )
print ( find_duplicates([1, 1, 2, 2, 2, 3, 3, 3, 3]) )
print ( find_duplicates([1, 1, 1, 2, 2, 2, 3, 3, 3, 3]) )
print ( find_duplicates([]) )



"""
    EXPECTED OUTPUT:
    ----------------
    []
    [1, 2]
    [1]
    [3, 4]
    [1, 2, 3]
    [1, 2, 3]
    []

"""