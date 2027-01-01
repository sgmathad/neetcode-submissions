class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

# []=[2, 20]=[]
# capacity = 1
class LRUCache:

    def __init__(self, capacity: int):
       self.first = Node(0, 0)
       self.last = Node(0, 0)
       self.first.next = self.last
       self.last.prev = self.first
       self.mapper = {}
       self.capacity = capacity
    

    def get(self, key: int) -> int:
        if key not in self.mapper:
            return -1
        
        node = self.mapper[key]
        self.update(node)
        self.insert_front(node)
        return node.val

    def insert_front(self, node):
        # move the node next.
        first = self.first.next
        node.next = first
        first.prev = node
        node.prev = self.first
        self.first.next = node

    def update(self, node):
       _next = node.next
       _prev = node.prev

       _next.prev = _prev
       _prev.next = _next
    
    def delete(self, node):
        self.update(node)
        key = node.key
        del self.mapper[key]
        del node

    def put(self, key: int, value: int) -> None:
        if key in self.mapper:
            node = self.mapper[key]
            # update the node and move it to the front
            node.val = value
            self.update(node)
            self.insert_front(node)
            return
        
        if len(self.mapper) == self.capacity:
            node = self.last.prev
            self.delete(node)

        node = Node(key, value)
        self.mapper[key] = node
        self.insert_front(node)
        
        