#Recursive methods added to existing
# Binary Search Tree class.

# 1. __r_contains(self, current_node, value)
# 2. r_contains(self, value)

###############################
# Node Class, just used to help 
# initialize node in Binary 
# Search Tree class
###############################

class Node:
    def __init__(self,value):
        self.value = value

        #Differentiating parameters
        # for BST
        self.left = None
        self.right = None


###################################
# Start of Binary Search Tree class
###################################

class BinarySearchTree:

    ###############################
    #I. Initialize/Construct the Tree
    ###############################
    def __init__(self):

        #Creating an emtpy tree
        # Will add value through insert
        self.root = None



    #################################
    #II. Recursive Insert - Two methods
    #################################

    #Method 2: Recursive Insert - Private Method
    def __r_insert(self, current_node, value):

        #The current_node parameter is the node 
        # we are currently at in the tree.

        #Base case: If current node is None, 
        # Create a new node with the value
        # and return it.
        if current_node == None:
            #Node(value) will create a 
            # new node with the value
            return Node(value)

        #If value is greater than current node value,
        # recursively call the method on the right child
        if value < current_node.value:
            current_node.left = self.__r_insert(current_node.left, value)

        #if value is less than current node value,
        # recursively call the method on the left child.
        if value > current_node.value:
            current_node.right = self.__r_insert(current_node.right, value)

        #Return the current node
        # after the value has been inserted.
        # The current node is now the parent 
        # of the new node that was inserted.
        return current_node

    #Method 1: Recursive Insert - Public Method
    #This method is called by the user. We use this
    # so we can start parsing from the root node.
    def r_insert(self, value):

        #If the root is None, create a new node 
        # with the value
        if self.root == None:
            self.root = Node(value)

        #Call the private method and
        # pass in the root node.
        self.__r_insert(self.root, value)




    #################################
    #III. Recursive Contains - Two methods
    #################################
    
    #Method 2: Recursive Contains - Private Method
    def __r_contains(self, current_node, value):

        #Base case: If current node is None, return False
        if current_node == None:
            return False

        #If value is equal to current node value, return True
        if value == current_node.value:
            return True

        #If value is less than current node value,
        # recursively call the method on the left child
        if value < current_node.value:
            return self.__r_contains(current_node.left, value)

        #If value is greater than current node value,
        # recursively call the method on the right child
        if value > current_node.value:
            return self.__r_contains(current_node.right, value)
        

    #Method 1: Recursive Contains - Public Method
    #This method is called by the user. We use this
    # so we can start parsing from the root node.
    def r_contains(self, value):

        #Call the private method and pass in the root node 
        # and value
        return self.__r_contains(self.root, value)



    ###################################
    #IV. Recursive Delete - Two methods
    ###################################

    # Method 3: Find Minimum Value - Private Method
    # To be used in Method 2
    def min_value(self, current_node):

        #Keep looping as long as the current 
        # node has a left child
        while current_node.left is not None:

            #Now set the current nodea as the left child
            current_node = current_node.left

        #Return the left most value.
        # Not the node, only value. 
        # This is because we will be 
        # deleting the node.
        return current_node.value


    #------------------#

    # Method 2: Recursive Delete - Private Method
    def __delete_node(self, current_node, value):

        #I. Base case: If current node is None, return None
        if current_node == None:
            return None

        #II. If value is less than current node value,
        # recursively call the method on the left child.
        #          47
        #         /
        #        30
        #       /
        #      21
        #     /
        #   None
        if value < current_node.value:
            current_node.left = self.__delete_node(current_node.left, value)

        #III. If value is greater than current node value,
        # recursively call the method on the right child
        #      47
        #       \
        #        21
        #         \
        #         None
        elif value > current_node.value:
            current_node.right = self.__delete_node(current_node.right, value)

        #IV. If value is equal to current node value, 
        # we have found the node to delete.
        # For leaf nodes and nodes with one child, 
        # we can just return the child node to the parent node.
        else:

            # Now we will delete the value/node,
            # and set the current node to the child node, 
            # if child node exists.

            #IV.a. if current node has no children, return None
            if current_node.left == None and current_node.right == None:
                return None

            #IV.b. if current node has one child, 
            # return the child node
            elif current_node.left == None:
                current_node = current_node.right

            #IV.c. if current node has one child,
            # return the child node
            elif current_node.right == None:
                current_node = current_node.left

            #IV.d. if current node has two children,
            # we need to find the minimum value in 
            # the right subtree.
            else:

                # Record the minimum value in the right subtree
                sub_tree_min = self.min_value(current_node.right)
                #Set current node value as the minimum value 
                # in the right subtree
                current_node.value = sub_tree_min
                # Set the right child of the current node as the result of
                # recursively calling the delete method on the right child
                # and passing in the minimum value in the right subtree.
                current_node.right = self.__delete_node(current_node.right, sub_tree_min)

                
        # Return the node that is now 
        # the parent of the deleted node.
        return current_node

    #------------------#

    #Method 1: Recursive Delete - Public Method
    #This method is called by the user. We use this
    # so we can start parsing from the root node.
    def delete_node(self, value):

        #Call the private method and pass in the root node
        self.root = self.__delete_node(self.root, value)




###################################
# End of Binary Search Tree class
###################################





################################################
################################################
################################################





##################################
#I. Create empty binary search tree 
##################################
print("I. Creating empty binary search tree\n")

#Create the tree and object
myTree1 = BinarySearchTree()
print(myTree1.root)

print("\n#---------------#\n")


##################################
#II. Recursive Contains - Check for 
# value in binary search tree 
##################################
print("II. Inserting values and checking for them.\n")

#Insert values
myTree1.r_insert(47)
myTree1.r_insert(21)
myTree1.r_insert(76)
myTree1.r_insert(18)
myTree1.r_insert(27)
myTree1.r_insert(52)
myTree1.r_insert(82)

print(f"Has 27? {myTree1.r_contains(27)}")
print(f"Has 17? {myTree1.r_contains(17)}")

print("\n#---------------#\n")


##################################
#III. Recursive Deletion
##################################

print("III. Recursively delete nodes\n")

#Create a new tree as below
myTree2 = BinarySearchTree()

#Insert values into the tree
myTree2.r_insert(2)
myTree2.r_insert(1)
myTree2.r_insert(3)

""" Tree is as below
      2
    /   \
   1     3
"""

# Print the tree values
print("Root: ", myTree2.root.value)
print("Root.left =", myTree2.root.left.value)
print("Root.right =", myTree2.root.right.value)

#Delete the node
myTree2.delete_node(2)

""" Tree is now as below
       3
      / \
     1  None
"""

# Print the tree values
print("\nRoot: ", myTree2.root.value)
print("Root.left =", myTree2.root.left.value)
print("Root.right =", myTree2.root.right)


print("\n#---------------#\n")