#https://leetcode.com/problems/add-two-numbers/
#Below solution was a result of misreading the problem 
# as sum through regular defined array-lists.

#------------------------------------------------#

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# class Solution:
#     def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

list1 = [2,4,3]
list1Number = 0

list2 = [5,6,4]
list2Number=0 

#print(len(list1)) 

#Convert first list into number
for i in range(len(list1),0,-1):

    digit = list1[i-1]
    exp = (10**(i-1))
    list1Calc = digit * exp
    #print("digit: ",digit,"exp: ",exp, "i: ", i)

    list1Number += list1Calc
#print(list1Number)

#Convert second list into number
for i in range(len(list2),0,-1):

    digit = list2[i-1]
    exp = (10**(i-1))
    list2Calc = digit * exp
    #print("digit: ",digit,"exp: ",exp, "i: ", i)

    list2Number += list2Calc
#print(list2Number)

#Sum of numbers from both lists
listSum = list1Number + list2Number
#print(listSum)

#Get number of digits in the final sum
lengthOfSum = len(str(listSum))
strListSum = str(listSum)

#Convert sum into a list in reverse order
finalList = []
for i in range(lengthOfSum, 0, -1):
    i-=1
    finalList.append(int(strListSum[i]))

print(finalList)