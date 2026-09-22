#Brute force - O(n^2)
def commonItemBruteForce(list1, list2):

    #loop through first list
    for i in list1:

        #Loop through second list and
        # check if it matches current 
        # item from the first list
        for j in list2:

            #Return value if matches
            if i==j:
                return i

    #Return None if no match is found      
    return None

#-------------------------------------------#

#Using dictionary - O(2n) ->= O(n)
def commonItemDictionary(list1, list2):

    #Create emtpy dictionary
    myDict = {}

    #Store all values from first list
    # in a the dictonary as key with 
    # value as True
    for i in list1:
        myDict[i] = True

    #Loop through second list
    for j in list2:
        if j in myDict:
            return j

    return False

#-------------------------------------------#

#Custom solution with just one for loop
def commonItemDictionary2(list1, list2):

    #Convert list2 into a dictionary
    # Keys are numbers and values are True
    list2Dict = dict.fromkeys(list2, True)

    #Loop through list1 using enumerate
    for i, list1Value in enumerate(list1):

        #Get matching key from list2
        # value -> value from list1
        matchingValue = list2Dict.get(list1Value)

        #Return matching value if exists
        if matchingValue:
            return list1Value

    #No value found
    return None

#-------------------------------------------#

#Custom solution with just one for loop,
# and pnly parses through smallest list.
def commonItemDictionary3(list1,list2):
    
    #Get List with least elements
    listToCheck = list1 if len(list1)<len(list2) else list2
    
    #Get the other list (most elements)
    listToFindMatch = list2 if listToCheck == list1 else list1
    
    #Convert list with most elements to a dictionary
    listToFindMatchDict = dict.fromkeys(listToFindMatch,True)
    
    # print(listToCheck)
    # print(listToFindMatchDict)
    
    #Loop through smallest list
    for i, ValueToReturn in enumerate(listToCheck):
        
        #Fetch 'smaller list' item from 'bigger list' dictionary.
        # This results in an automatic match. No value returned
        # in case of no match.
        matchingValue = listToFindMatchDict.get(ValueToReturn)
        
        #If a value is returned, condition will be True
        if matchingValue:
            print(matchingValue)
            return ValueToReturn
    
    return None

#-------------------------------------------#

list1 = [1,3,5]
list2 = [2,4,5]

print("Common item through brute force: ", commonItemBruteForce(list1, list2))
print("Common item through dictionary: ", commonItemDictionary(list1, list2))
print("Common item through dictionary 2: ", commonItemDictionary2(list1, list2))