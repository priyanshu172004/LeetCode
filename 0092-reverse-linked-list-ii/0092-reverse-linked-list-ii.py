# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head
        
        first = head
        second = head

        countFirst = 1
        countSecond = 1

        while countFirst != left:
            first = first.next
            countFirst += 1
        while countSecond != right:
            second = second.next
            countSecond += 1
        
        pre_first = dummy
        pre_second = dummy

        while pre_first.next != first:
            pre_first = pre_first.next
        while pre_second.next != second:
            pre_second = pre_second.next

        prev = None
        curr = first

        for i in range(right - left + 1):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        pre_first.next = prev
        first.next = curr

        return dummy.next 

        

        