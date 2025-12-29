from transaction_type import TransactionType
from block import Block

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.pending_transactions = []

    def create_genesis_block(self):
        return Block(0, "System", "System", 0, TransactionType.REWARD, "0")

    def add_transaction(self, sender, receiver, amount, transaction_type=TransactionType.PAYMENT):
        self.pending_transactions.append({
            "sender": sender,
            "receiver": receiver,
            "amount": amount,
            "transaction_type": transaction_type
        })

    def process_transactions(self):
        for transaction in self.pending_transactions:
            last_block = self.get_latest_block()
            new_block = Block(
                len(self.chain),
                transaction["sender"],
                transaction["receiver"],
                transaction["amount"],
                transaction["transaction_type"],
                last_block.hash
            )
            self.chain.append(new_block)
        self.pending_transactions = []

    def get_latest_block(self):
        return self.chain[-1]

    def get_balance(self, user):
        balance = 0
        for block in self.chain:
            if block.sender == user:
                balance -= block.amount
            if block.receiver == user:
                balance += block.amount
        return balance
