# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        dec = ""
        temp = head 
        while temp is not None:
            dec = dec + str(temp.val) 
            temp = temp.next 
        return int(dec, 2)

        