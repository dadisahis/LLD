class Node:
    def __init__(self, key,val):
        self.key = key
        self.val = val
        self.freq = 1
        self.nt = self.prev = None


class DLL:
    def __init__(self):
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.si = 0
        self.head.nt, self.tail.prev = self.tail, self.head


    def add(self, node:Node):
        node.prev, node.nt = self.head, self.head.nt
        self.si+=1
        self.head.nt.prev = node
        self.head.nt = node

    def remove(self, node):
        nt, prev = node.nt, node.prev
        prev.nt, nt.prev = nt, prev
        self.si-=1

    def remove_last(self):
        if self.tail.prev ==self.head:
            return
        last = self.tail.prev
        self.remove(last)
        return last

class LFUCache:
    def __init__(self, limit):
        self.limit=limit
        self.key_mp = {}
        self.freq_mp ={}
        self.minFreq = 0

    def update(self, node):
        freq = node.freq
        self.freq_mp[freq].remove(node)
        if self.minFreq == 0 and self.freq_mp[self.minFreq].si == 0:
            self.minFreq+=1
        freq+=1
        node.freq= freq
        if freq  not in self.freq_mp:
            self.freq_mp[freq] = DLL()
        self.freq_mp[freq].add(node)

    def get(self ,key):
        if key not in self.key_mp:
            print(f"Key: {key} not found")
            return
        node = self.key_mp[key]
        self.update(node)
        return node.val

    def put(self, key, val):
        if self.limit == 0:
            return
        if key in self.key_mp:
            node =self.key_mp[key]
            node.val = val
            self.update(node)
        else:
            if len(self.key_mp)==self.limit:
                lfu_dll = self.freq_mp[self.minFreq]
                lru = lfu_dll.remove_last()
                if lru:
                    del self.key_mp[lru.key]
            node = Node(key, val)
            self.key_mp[key]= node
            self.minFreq = 1
            if 1 not in self.freq_mp:
                self.freq_mp[1] = DLL()
            self.freq_mp[1].add(node)
    def print_cache(self):
            if len(self.key_mp)>0:
                for key, val in self.key_mp.items():
                    print(f"Key={key}, val={val.val}, freq={val.freq}")
            return


def main():
    cache = LFUCache(limit=3)
    cache.put(1, 3)
    cache.put(2, 4)
    cache.put(5, 6)

    print(cache.print_cache())
    print(cache.get(2))
    print(cache.get(1))
    print(cache.get(2))

    cache.put(4,8)

    print(cache.print_cache())

if __name__ == '__main__':
    main()