# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        count = 0
        listy = {}
        curr = head
        while curr != None:
            listy[count] = curr

            curr = curr.next
            count += 1

        if n == count:
            return None

        listy.get(count - n - 1).next = listy.get(count - n + 1)

        return head