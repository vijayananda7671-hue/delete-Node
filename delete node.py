def deleteNode(self,head,x):
    if head is None and head.next is None:
        return None
    if x==1:
        return head.next
    temp=head
    cnt=1 
    while cnt < x - 1 and temp.next !=None:
        temp=temp.next
        cnt+=1 
    if temp.next!=None:
        temp.next=temp.next.next 
    return head 
