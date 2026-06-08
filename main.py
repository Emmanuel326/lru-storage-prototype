from src.cache import LRUCache
from src.backend import DiskBackend

# Simulation constants
BLOCK_SIZE = 4096
CACHE_CAPACITY = 100

cache = LRUCache(CACHE_CAPACITY, BLOCK_SIZE)
disk = DiskBackend(block_size=BLOCK_SIZE)

def write_request(block_id, data):
    # Data plane flow: Write-through
    # 1. Update persistent store
    disk.write_block(block_id, data)
    # 2. Update cache
    cache.put(block_id, data)
    print(f"Write successful: Block {block_id}")

# Example usage
write_request(0, b"A" * BLOCK_SIZE)
