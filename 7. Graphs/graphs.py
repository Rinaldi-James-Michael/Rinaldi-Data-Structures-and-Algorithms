#Concepts covered in video: 
# Adjacencny Matrix and Adjacency list
# V is the verteces, E is edges (connected nodes)

# Space Complexity: 
# Square matrix     A.M. -> O(|V|^2)
# List of edges     A.L. -> O(|V|+|E|)

# Time Complexity: Adding a Vertex
# Square matrix     A.M. -> O(|V|^2)
# List of edges     A.L. -> O(1)

# Time Complexity: Adding an Edge
# Square matrix     A.M. -> O(1)
# List of edges     A.L. -> O(1)

# Time Complexity: Removing an Edge
# Square matrix     A.M. -> O(|V|^2)
# List of edges     A.L. -> O(|V|+|E|)



###################################
# Start of Graph class
###################################

class Graph:

    #Initialize the class
    def __init__(self):

        #Create an empty dictionary
        self.adjList = {}

    #-----------------------------#

    #Print the graph
    def printGraph(self):

        #Loop through the adjList (Dictionary) 
        for vertex in self.adjList:

            #Print the vertex(key)
            #  and edges(values) which are listed in the key.
            print(vertex," : ",self.adjList[vertex])

    #-----------------------------#

    #Add a vertex/key to the graph/dictionary
    def addVertex(self,vertex):

        #Verify if the vertex doesn't already
        # exist as a key in the dictionary.
        if vertex not in self.adjList.keys():

            #Set the key's value as an empty list
            self.adjList[vertex] = []

            #Confirm function succeeded.
            return True

        #If a key already exists
        return False

    #-----------------------------#

    #Add edges to verteces.
    # i.e. record nodes connected to verteces
    # v1 and v2 are the verteces you want to connect.
    def addEdge(self, v1, v2):

        #if both verteces exist
        if (v1 in self.adjList.keys()) and (v2 in self.adjList.keys()):

            #Add connected verteces to each other's
            # lists.
            self.adjList[v1].append(v2)
            self.adjList[v2].append(v1)

            #confirm addition succeeded
            return True

        #If v1 and v2 don't exist
        return False

    #-----------------------------#

    #Remove edges from verteces
    # similar to adding them.
    def removeEdge(self, v1, v2):

        #If both verteces exist
        if (v1 in self.adjList.keys()) and (v2 in self.adjList.keys()):

            #Use try clause, since verteces
            # can exist, but also not be linked.
            try:
                #Remove connected verteces from
                # each other's lists
                self.adjList[v1].remove(v2)
                self.adjList[v2].remove(v1)

            #Catch ValueError
            except ValueError:
                pass

            #Confirm removal success
            return True

        #If v1 and v2 don't exist
        return False

    #-----------------------------#
    #Remove a vertex, and it's record
    # from linked verteces.
    def removeVertex(self, vertex):

        #If the vertex exists in the
        # dictionary.
        if vertex in self.adjList.keys():

            #Remove record of 'vertex' from edges.
            #Loop through edges/verteces that
            # are linked with the input vertex.
            for otherVertex in self.adjList[vertex]:

                #Remove input vertex which is present
                # in the edge/connected vertex
                self.adjList[otherVertex].remove(vertex)

            #After the links are removed, delete the vertex.
            del self.adjList[vertex]

            #Confirm function success
            return True

        #Vertex doesn't exist
        return False


###################################
# End of Graph class
###################################





################################################
################################################
################################################





##################################
#I. Create queue with a node & print
##################################
print("I. Create the Adjacency List (Graph), add a vertex, and print\n")

#Create the graph object from our Class
myGraph = Graph()

#Add a vertex.
# int type used as example
myGraph.addVertex(1)
myGraph.addVertex(2)

#Print the graph (Dictionary)
myGraph.printGraph()

print("\n#---------------#\n")


##################################
#II. Add edges to verteces
##################################
print("II. Add edges to verteces.\n")

myGraph.addEdge(1,2)

myGraph.printGraph()

print("\n#---------------#\n")


##################################
#III. Remove edges from verteces
##################################
print("III. Remove edges. i.e. Remove links between two verteces.\n")

myGraph.addVertex(3)
myGraph.addVertex(4)
myGraph.addEdge(1,3)
print("Graph before edge removal")
myGraph.printGraph()

myGraph.removeEdge(1,2)
print("\nGraph after edge removal (1,2)")
myGraph.printGraph()

myGraph.removeEdge(1,4)
print("\nGraph after edge removal (2,4)")
myGraph.printGraph()

print("\n#---------------#\n")


##################################
#III. Remove vertex and it's record
# from linked verteces.
##################################
print("IV. Remove vertex and links they have.\n")

#Add two more verteces
myGraph.addVertex(5)
myGraph.addVertex(6)

myGraph.addEdge(4,1)
myGraph.addEdge(4,6)
myGraph.addEdge(2,1)
myGraph.addEdge(4,5)
myGraph.addEdge(1,6)
myGraph.addEdge(2,5)
print("\nGraph before vertex removal!")
myGraph.printGraph()

myGraph.removeVertex(5)
print("\nGraph after vertex removal (5)")
myGraph.printGraph()

print("\n#---------------#\n")