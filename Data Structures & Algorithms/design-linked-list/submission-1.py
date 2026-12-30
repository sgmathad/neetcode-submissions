class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.first = None
        self.last = None
        self.length = 0

    def get(self, index: int) -> int:
        if index >= self.length or not self.first:
            return -1
        
        traverser = self.first
        for _ in range(index):
            traverser = traverser.next
        
        return traverser.val


    def addAtHead(self, val: int) -> None:
        node = Node(val)
        self.length += 1
        if not self.first:
            self.first = node
            self.last = node
            return
        node.next = self.first
        self.first = node
        

    def addAtTail(self, val: int) -> None:
        node = Node(val)
        self.length += 1
        if not self.first:
            self.first = node
            self.last = node
            return
        
        self.last.next = node
        self.last = node

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.length:
            return
        if index == 0:
            return self.addAtHead(val)
        if index == self.length:
            return self.addAtTail(val)
        
        traverser = self.first
        follower = None
        node = Node(val)
        self.length += 1

        for _ in range(index):
            follower = traverser
            traverser = traverser.next
        
        node.next = traverser
        follower.next = node

        return



    def deleteAtIndex(self, index: int) -> None:
        if index >= self.length or not self.first:
            return
        
        if index == 0:
            self.first = self.first.next
        
        else:
            follower, traverser = None, self.first

            for _ in range(index):
                if traverser == self.last:
                    break
                follower = traverser
                traverser = traverser.next
            
            if traverser:
                if traverser == self.last:
                    self.last = follower
                follower.next = traverser.next
            

        self.length -= 1
        return



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)