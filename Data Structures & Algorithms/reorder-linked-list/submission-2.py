# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:


        ## find the middle 
        slow, fast=head,head
        while fast.next and fast.next.next: 
            slow=slow.next
            fast=fast.next.next
        
        curr=slow.next
        slow.next=None 
        prev=None 
        while curr:
            nxt=curr.next
            curr.next=prev
            curr,prev=nxt,curr

        first,second=head,prev

        while second:
            first_next=first.next
            second_next=second.next
            first.next=second
            second.next=first_next
            first,second=first_next,second_next







        