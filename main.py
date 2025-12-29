# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        problem: find the node where the cucle begins in a linkedlist 
        return none if theres no cycle
        """

        if not head or not head.next:
            return None
        
        #detect if cycle exist
        slow= head
        fast= head

        while fast and fast.next:
            slow= slow.next
            fast= fast.next.next

            if slow==fast:
                break
        
        if not fast or not fast.next:
            return None
        
        slow= head

        while slow!= fast:
            slow= slow.next
            fast= fast.next
        return slow
def create_cycle_list(values,pos):

    if not values:
        return None
    nodes=[ListNode(val) for val in values]

    for i in range(len(nodes)-1):
        nodes[i].next = nodes[i+1]

    if pos>=0 and pos< len(nodes):
        nodes[-1].next = nodes[pos]
    return nodes[0]
        