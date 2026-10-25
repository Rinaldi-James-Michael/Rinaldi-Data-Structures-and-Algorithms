#Concepts covered in video:
# Heaps, randomly placed elements
#
# For below formula to work, do not use index '0' (first index)
# left child = 2 * parentIndex
# right_child = 2 * parentIndex + 1
#
# Example of a parent and child node index using formula
# Parent is at 3, Child is at 6 (left child) and 7 (right child)
#
# Using simple algebra, we can find the parent of a child 
# node using the following formula:
# parent = childIndex / 2
#
# If using index '0'
# left child = 2 * parentIndex + 1
# right_child = 2 * parentIndex + 2
# parent = (childIndex - 1) / 2


###################################
# Start of Heap class
###################################

class MaxHeap:

    #Initialize the class
    def __init__(self):

        #Create the empty list,
        # which is how we structure
        # our heap.
        self.heap = []

    #-----------------------------#

    #Left child - Index '0' not empty
    def leftChild(self, index):
        return 2 * index + 1

    #Right child = Index '0' not empty
    def rightChild(sel, index):
        return 2 * index + 2

    #Parent - Index '0' not empty
    def parent(self, index):
        return (index - 1) // 2

    #Function to swap two nodes
    def swap(self, index1, index2):

        # Swap values just by index values
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]

    #-----------------------------#

    #Insert value in the heap
    def insert(self, value):

        #Add value to the last available slot in the list
        self.heap.append(value)

        # Get index of the current node 
        # (last index of the list)
        current = len(self.heap) - 1

        # Run while loop and arrange as per value,
        # by swapping with parent if it's value is higher.
        #
        # 1. When current node index is more than 0. 
        # 2. Current should not be the top-most/root node.
        # 3. Current node's value is bigger than parent node's value.
        while (
            current>0 
            and self.heap[current] > self.heap[ self.parent(current) ]
        ):

            #Swap the current node with it's parent
            self.swap(current, self.parent(current))

            #Update the current node index as 
            # the parent's index.
            current = self.parent(current)


    #-----------------------------#

    #Create the sinkDown method that will
    # be used to update/rearrange nodes
    # in the heap. Used in remove in this
    # case.
    # Index contains the value we need to
    # sink.
    def sinkDown(self, index):

        #Store provided index.
        maxIndex = index

        #Run infinitely till value
        # returned.
        while True:

            #Get the left and right child
            # of provided index.
            leftIndex = self.leftChild(index)
            rightIndex = self.rightChild(index)

            #First check left child.
            # Left child only exists if index is less
            # than the length of the heap.
            # If left child is greater than parent.
            if (
                leftIndex < len(self.heap)
                and
                self.heap[leftIndex] > self.heap[maxIndex]
                ):

                #Update maxIndex as the left child's index.
                maxIndex = leftIndex

            #Then check right child.
            # Right child only exists if index is less
            # than the length of the heap.
            # If right child is greater than parent.
            if (
                rightIndex < len(self.heap)
                and
                self.heap[rightIndex] > self.heap[maxIndex]
                ):

                #Update maxIndex as the right child's index.
                maxIndex = rightIndex



            # if maxIndex and index are not
            # the same, swap the values across
            # their respective index.
            if maxIndex != index:

                #Swap the parent and child
                # across their index.
                self.swap(index, maxIndex)

                # Update the index to value/position
                # the value we are trying to sink.
                index = maxIndex

            #else when maxIndex and index are 
            # the same. Return out of the function.
            else:
                return

    #-----------------------------#

    #Remove top-most/root node
    def remove(self):

        #If heap is empty
        if len(self.heap) == 0:
            return None

        #If heap is size 1
        if len(self.heap) == 1:

            #Use the list.pop() in-built function
            # to get the last value from the list
            # and return it.
            return self.heap.pop()

        #If heap size is more than 1..

        #Record root value
        maxValue = self.heap[0]

        #Removing the root would then mean two 
        # new roots. Do the below to solve that.

        #Reassign last value in the heap/list
        # to root. Using list.pop()
        self.heap[0] = self.heap.pop()

        #Rearrange heap as per value.
        self.sinkDown(0)

        #Return value that was removed.
        return maxValue

###################################
# End of Heap class
###################################





################################################
################################################
################################################





##################################
#I. Create queue with a node & print
##################################
print("I. Create a heap and insert nodes.\n")

#Create the heap object from the class
myHeap = MaxHeap()

#Insert data into the heap
myHeap.insert(99)
myHeap.insert(72)
myHeap.insert(61)
myHeap.insert(58)

#Print the heap list
print("Heap created")
print(myHeap.heap)

#Insert a node to test swapping.
myHeap.insert(75)

#Print the heap list again
print("\nHeap after inserting value 75")
print(myHeap.heap)

print("\n#---------------#\n")




##################################
#II. Remove root from the heap
##################################
print("II. Remove root from the heap.\n")

#Remove root once and print the result.
myHeap.remove()
print("\nHeap after first remove.")
print(myHeap.heap)

#Remove root again and print the result.
myHeap.remove()
print("\nHeap after second remove.")
print(myHeap.heap)

print("\n#---------------#\n")