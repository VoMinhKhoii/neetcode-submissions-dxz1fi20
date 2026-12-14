# LRU means we remove the node that last being used, not by frequency.
# --> Doubly linked list for O(1 deletion)
class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}                  # key -> Node

        # Dummy ends -> So every real node always has a real prev and next
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    def remove(self, node):
        # unlink node: connect its prev and next to each other
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert(self, node):
        # put node just before self.right (the newest spot)
        node.prev, node.next = self.right.prev, self.right
        self.right.prev, node.prev.next = node, node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self.remove(node)
        self.insert(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.remove(self.cache[key])
            self.insert(self.cache[key])
        else:
            new = Node(key,value)
            self.insert(new)
            self.cache[key] = new

        if len(self.cache) > self.cap:
            lru= self.left.next
            self.remove(lru)
            del self.cache[lru.key]