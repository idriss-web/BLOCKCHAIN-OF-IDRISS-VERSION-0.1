import hashlib
import time

class Block:
    def __init__(self, index, sender, receiver, amount, transaction_type, previous_hash=''):
        self.index = index
        self.timestamp = time.time()
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.transaction_type = transaction_type
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.sender}{self.receiver}{self.amount}{self.transaction_type}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()
