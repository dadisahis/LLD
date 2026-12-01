'''
Requirements
Support get(key) ant put(key, val) operation 
Remove the least recetnly used key val from cache if the cache limit is hit
Both get and put should update recency


NFR:
1. get and put should be O(1)
2. thread safe on concurrency
3. Modularity 
4. Memmory efficient
''' 
import threading


class Node:
    def __init__(self, key, val):
        self.key =  key
        self.val = val
        self.nt=  self.prev = None

class DLL:
    def __init__(self):
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.nt, self.tail.prev = self.tail, self.head

    def add_node(self, nd:Node):
        nd.prev, nd.nt = self.head.prev, self.head.nt
        
        self.head.nt.prev = nd
        self.head.nt = nd
        
    def remove(self, nd:Node):
        nt, prev = nd.nt, nd.prev
        prev.nt, nt.prev = nt, prev

    def add_first(self, node:Node):
        self.remove(node)
        self.add_node(node)
    def remove_last(self)-> Node:
        if self.tail.prev == self.head: 
            return None
        last = self.tail.prev
        self.remove(last)
        return last

class LRUCache:
    def __init__(self, limit):
        self.limit =  limit
        self.dll = DLL()
        self.cache={}
        self._lock = threading.Lock()
    def put(self, key, val):
        with self._lock:
            if key in self.cache:
                node = self.cache[key]
                node.val = val
                self.dll.add_first(node)
            else:
                if len(self.cache)==self.limit:
                    last = self.dll.remove_last()
                    print(last.val, last.key)
                    if last:
                        del self.cache[last.key]
                node = Node(key, val)
                self.dll.add_node(node)
                self.cache[key]= node
            print(f"Added {key}: {val} in cache")
    def get(self,key):
        with self._lock:
            if key not in self.cache:
                print(f"Key not found in Cache")
                return 
            node = self.cache[key]
            self.dll.add_first(node)
            return node.val
    def print_cache(self):
        with self._lock:
            for key, val in self.cache.items():
                print(f"Key:{key}, Val: {val.val}")


def main():
    cache = LRUCache(3)
    cache.put("TV", "Samsung")
    cache.put("Radio", "Marshal")
    cache.put("Watch", "Casio")
    print(cache.get("TV"))
    cache.print_cache()
    cache.put("Phone", "Apple")
    cache.print_cache()


if __name__ == '__main__':
    main()
            
