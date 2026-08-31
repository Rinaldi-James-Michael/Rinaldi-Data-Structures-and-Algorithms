###################################
# Start of Hash table class
###################################

class HashTable:

    #####################################
    #Initialize/Construct the Table
    # Default Size - 7 (Index 0 to 6), 
    # not 8 since index 7 would increase 
    # randomness.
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
        # many key-value pairs. 
        self.data_map[index].append([key,value])


    #####################################
    # Get item - Get value from table
    # with key as input
    #####################################
    def getItem(self,key):

        #Get index value by
        # calculating hash value.
        index = self.hash(key)

        #
        if self.data_map[index] is not None:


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