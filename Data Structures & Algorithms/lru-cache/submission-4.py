from dataclasses import dataclass

@dataclass
class Node:
    key: int
    val: int
    nxt: Node
    prv: Node

class LinkedList:
    def __init__(self):
        self.left, self.right = Node(-1, -1, None, None), Node(-1, -1, None, None)

        self.left.nxt = self.right
        self.right.prv = self.left

    def remove(self, node: Node):
        node.prv.nxt = node.nxt
        node.nxt.prv = node.prv
    
    def get_lru(self):
        return self.right.prv

    def insert(self, node: Node):
        temp = self.left.nxt

        node.nxt = temp
        temp.prv = node
        node.prv = self.left
        self.left.nxt = node

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.node_map: dict[int, Node] = {}
        self.node_list = LinkedList()

    def get(self, key: int) -> int:
        if key not in self.node_map:
            return -1
        
        node = self.node_map[key]
        self.node_list.remove(node)
        self.node_list.insert(node)

        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.node_map:
            node = self.node_map[key]
            node.val = value
            self.node_list.remove(node)
            self.node_list.insert(node)
            return
        
        node = Node(key, value, None, None)
        self.node_map[key] = node
        self.node_list.insert(node)

        if len(self.node_map) > self.capacity:
            lru = self.node_list.get_lru()
            del self.node_map[lru.key]
            self.node_list.remove(lru)
