#https://leetcode.com/problems/add-two-numbers/
#Solution from NEETCODE:
# https://www.youtube.com/watch?v=wgFPrzTjm7s

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

#Solution below using Carry method.
class Solution:

    #Function with 2 linked lists as input.
    # Optional -> function from 'typing' module/class. 
    # As suggested, input and output is optional. Edge cases to be handled accordingly.
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        #Dummy node to avoid edge case of
        # inserting node into a linked list from
        # within this function. dummy value = 0
        dummy = ListNode()


        #------variables used in loop------#
        #Set up a current node variable,
        # and temporarily assign the same 
        # dummy value.
        currentNode = dummy

        #Carry variable to catch second digit
        # in a sum. Set as 0 for now.
        carry = 0
        #------variables used in loop------#

        # l1 and l2 are linked lists.
        # l1.val and l2.val are the first nodes
        # l1.next.val and l2.next.val are the second nodes
        # l1.next.next.val and l2.next.next.val are the third nodes


        #-----------While loop-----------#
        # Condition: l1 or l2 is True, 
        #  or carry is True is edge case.
        # i.e. If at leaset one of these 
        # variables has a value.
        # Action:
        # Loop through each node in the list.
        while l1 or l2 or carry:

            #Ternary expressions are faster,
            # hence if statements commented.

            #------Store node value--------#
            #Record first list's node value
            # if not empty.
            v1 = l1.val if l1 else 0
            # if l1:
            #     v1 = l1.val
            # else:
            #     v1 = 0

            #Record second list's node value
            # if not empty.
            v2 = l2.val if l2 else 0
            # if l2:
            #     v2 = l2.val
            # else:
            #     v2 = 0
            #------Store node value--------#


            #-----Calculate and store, sum and it's carry-------#
            # Calculate sum of both list's
            # corresponding nodes. And the carry.
            val = v1 + v2 + carry

            #Divide and only return integer to get
            # the carry over of a 2 digit result.
            # eg. carry of 15 is '1'
            carry = val // 10

            #Get the first digit of the above sum.
            # eg. val of 15 is '5'
            val = val % 10
            #-----Calculate and store, sum and it's carry-------#


            #----------Create Node and Move tracker----------#
            # First iteration: Create a new node after dummy.
            # Second, third..etc. iteration: Create a new node 
            # after the Current Node (tracker).
            #
            # with the value 'val' calculated above.
            currentNode.next = ListNode(val)

            # Move the currentNode (tracker) ahead by one node.
            # So that the next loop starts from the next node.
            currentNode = currentNode.next
            #----------Create Node and Move tracker----------#


            #------Get next node to run in loop------#
            l1 = l1.next if l1 else None
            # if l1:
            #     l1 = l1.next
            # else:
            #     l1 = None

            l2 = l2.next if l2 else None
            # if l2:
            #     l2 = l2.next
            # else:
            #     None
            #------Get next node to run in loop------#


        #-----------While loop-----------#

        #Return result as dummy.next.
        # Dummy = 0 and is the first node in
        # this temporary linked list. The 
        # following nodes are what we require.
        # And we just need the second node as 
        # result. We can get the remaining nodes
        # from there using .next repeatedly.
        return dummy.next

#End of solution class.

#------------------------Testing-------------------------#

# Create first linked list: (2 -> 4 -> 3)
l1 = ListNode(2)
l1.next = ListNode(4)
l1.next.next = ListNode(3)

# Create second linked list: (5 -> 6 -> 4)
l2 = ListNode(5)
l2.next = ListNode(6)
l2.next.next = ListNode(4)

# Creation class Solution's object
solution = Solution()

#Call function and store result.
result = solution.addTwoNumbers(l1, l2)

# Print the resulting linked list,
# by fetching the second node and parsing
# with .next till we get an empty node.
while result:
    print(result.val, end=" ")
    result = result.next