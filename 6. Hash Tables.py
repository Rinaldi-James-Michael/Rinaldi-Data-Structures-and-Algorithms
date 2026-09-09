###################################
# Start of Hash table class
# Average time complexity for 
# search, insert and delete is O(1)
###################################

class HashTable:

    #####################################
    #Initialize/Construct the Table
    # Default Size - 7 (Index 0 to 6), 
    # not 8 since index 7 would increase 
    # randomness. Can be overridden by 
    # providing size as input during 
    # object creation.
    #####################################
    def __init__(self, size = 7):

        #Create variable data map
        # with 'size' number of items
        # in it containing no value.
        self.data_map = [None] * size


    #####################################
    # Calculate hash value for key, which 
    # gives you the index to place the 
    # value in.
    #####################################
    def hash(self,key):

        #Hash value to return
        myHash = 0

        #print("Hash values calculation:")

        #Loop through all letters
        # in the provided key
        for letter in key:

            #Calculate the hash value
            # ord -> ordinal to convert letter to ASCII value
            # 23 -> Just a prime number chosen. Any prime number can be used 
            # to ensure unpredictability.
            # % -> Modulo operator. Gives you "remainder" of a division, with
            # logic being, all remainders will be 0 to length of map
            myHash = (myHash + ord(letter) * 23) % len(self.data_map)

            #print(f"ASCII value -> {ord(letter)}, Hash value upto letter {letter} is {myHash}")

        #return the hash value
        return myHash
    

    #####################################
    # Print Hash Table
    #####################################
    def printTable(self):

        #Loop through data map
        # Enumerate used since it's easier to 
        # get index and value.
        for i, val in enumerate(self.data_map):
            print(i, ": ", val)


    #####################################
    # Set item - Place value in table, by
    # providing key and value
    #####################################
    def setItem(self, key, value):

        #Calculate index to place value in
        index = self.hash(key)

        #Verify if index has no value
        if self.data_map[index] == None:
            #Set value to an empty list
            self.data_map[index] = []

        #Append/add key-value pair/list to the
        # above empty list. The list can have 
        # many key-value pairs, hence, we use 
        # 'append' instead of '='.
        self.data_map[index].append([key,value])


    #####################################
    # Get item - Get value from table
    # with key as input
    #####################################
    def getItem(self,key):

        #Get index value by
        # calculating hash value.
        index = self.hash(key)

        #Get the list at the Hash Table's index.
        listAtIndex = self.data_map[index]

        #Check if value exists at the index
        if listAtIndex is not None:

            #Loop through values inside the sub-list
            # which is at the hash table's index.
            for i in range( len(listAtIndex) ):

                #Verify if the key at that index matches
                # the key fetched from function input.
                # i -> index of specific key-value pair 
                # (which is is a sub list inside the hash table list)
                # 0 -> index of the key in the key-value pair list.
                if listAtIndex[i][0] == key:

                    #Return the value at index i
                    # 1 -> index of the value in the key-value 
                    # pair list.
                    return listAtIndex[i][1]

        #If key not found in the above if statement,
        return None


    #######################################
    # Keys - Get all keys in the hash table
    #######################################
    def keys(self):

        #Create a list to hold all keys
        allKeys = []

        #Loop through the hash table
        for i in range( len(self.data_map)):

            #If index in hash table has a value,
            # then proceed.
            if self.data_map[i] is not None:

                #Loop through the sub-list at the 
                # hash table's index (i).
                for j in range( len(self.data_map[i]) ):

                    #Store the key-value pair
                    keyValuePair = self.data_map[i][j]

                    #Append the key to the allKeys list
                    # 0 is key, and 1 is value
                    allKeys.append(keyValuePair[0])

        #Return the list of all keys
        return allKeys

###################################
# End of Hash table class
################################### 





################################################
################################################
################################################





##################################
#I. Create hash table
##################################
print("I. Creating empty Hash table and print it.\n")

#Create the Hash Table object
myHashTable = HashTable()

#Print the Hash Table
myHashTable.printTable()

print("\n#---------------#\n")


##################################
#II. Create key-value pairs and
# place in the hash table.
##################################
print("II. Insert key-value pairs in Hash table.\n")

#Calculate and set items in the table
myHashTable.setItem('bolts', 1400)
myHashTable.setItem('washers', 50)
myHashTable.setItem('lumber', 70)
myHashTable.setItem('axe', 100)

#print the table
myHashTable.printTable()

print("\n#---------------#\n")


##################################
#III. Get value from hash table 
# with key as input.
##################################
print("III. Get value from Hash table with key as input\n")

#Get value for each key
print("Value for key 'bolts':", myHashTable.getItem('bolts'))
print("Value for key 'washers':", myHashTable.getItem('washers'))
print("Value for key 'lumber':", myHashTable.getItem('lumber'))
print("Value for key 'axe':", myHashTable.getItem('axe'))

print("\n#---------------#\n")


##################################
#IV. Get all Keys from the hash 
# table.
##################################
print("IV. Get all keys from Hash table.\n")

#Get all keys
allKeys = myHashTable.keys()
print("All keys in the hash table:", allKeys)

print("\n#---------------#\n")