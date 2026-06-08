from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int, block_size: int):
        self.capacity =capacity
        self.block_size = block_size
        sekf.cache = OrderedDict() #key: blobk_id, value: bytearray

    def get(self, blobk_id):
        if blobk_id not in self.cache:
            return None
        #mark as recently used
        self.cache.move_to_end(blobk_id)
        return self.cache[blobk_id]
    
    def put(self,blobk_id,data):
        if block_id in self.cache:
            self.cache.move_to_end(block_id)
        self.cache[block_id] = data 

        #Eviction policy
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)
