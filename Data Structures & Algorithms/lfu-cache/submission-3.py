class Node:
    def __init__(self, key: int = None, val: int = None):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None


class LinkedList:
    def __init__(self):
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left
        self._length = 0

    def length(self) -> int:
        return self._length

    def push_left(self, node: Node) -> None:
        node.next = self.left.next
        self.left.next.prev = node
        self.left.next = node
        node.prev = self.left
        self._length += 1

    def delete(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        self._length -= 1

    def pop_right(self) -> Node | None:
        if self._length == 0:
            return None
        node = self.right.prev
        self.delete(node)
        return node


class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lfu_counter = 0
        self.node_map: dict[int, Node] = {}
        self.freq_map: dict[int, LinkedList] = defaultdict(LinkedList)

    def _update_freq(self, node: Node) -> None:
        old_freq = node.freq
        old_list = self.freq_map[old_freq]
        old_list.delete(node)

        if old_freq == self.lfu_counter and old_list.length() == 0:
            self.lfu_counter += 1

        node.freq += 1
        self.freq_map[node.freq].push_left(node)

    def get(self, key: int) -> int:
        if key not in self.node_map:
            return -1
        node = self.node_map[key]
        self._update_freq(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.node_map:
            node = self.node_map[key]
            node.val = value
            self._update_freq(node)
            return

        if len(self.node_map) >= self.capacity:
            evicted = self.freq_map[self.lfu_counter].pop_right()
            if evicted is not None:
                del self.node_map[evicted.key]

        new_node = Node(key, value)
        self.node_map[key] = new_node
        self.freq_map[1].push_left(new_node)
        self.lfu_counter = 1