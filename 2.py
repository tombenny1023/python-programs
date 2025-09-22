class solution:
    
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
     a=[]
     while(head):
        a.append(head.val)
        if head:
           head=head.next
           a.reverse()
           print(a)
    
    