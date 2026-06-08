import os

clas DiskBackend:
    def __init__(self, filename="storage.bin", block_size=4096):
        self.filename=filename
        self.block_size=block_size
        #initialize file if it does not exist
        if not os.path.exists(self.filename):
            open(self.filename, 'wb').close()

    def write_block(self, block_id, data):
        offset=block_id * self.block_size
        with open(self.filename, 'r+b') as f:
            f.seek(offset)
            f.write(data)

    def read_block(self, block_id):
        offset=block_id*self.block_size
        with open(self.filename, 'rb')as f:
            f.seek(offset)
            return f.read(self.block_size)


