class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        tbl = {}
        curr = head

        # Pass 1: Create a copy of every node
        while curr:
            tbl[curr] = Node(curr.val)
            curr = curr.next

        # Pass 2: Connect next and random pointers
        curr = head

        while curr:
            newNode = tbl[curr]

            newNode.next = tbl.get(curr.next)
            newNode.random = tbl.get(curr.random)

            curr = curr.next

        return tbl[head]