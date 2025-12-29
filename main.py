from blockchain import Blockchain
from visualizer import BlockchainVisualizer

my_blockchain = Blockchain()

my_blockchain.add_transaction("Idriss", "John", 50)
my_blockchain.add_transaction("Jesus", "Moses", 20)


my_blockchain.process_transactions()

visualizer = BlockchainVisualizer(my_blockchain)
visualizer.create_graph()
visualizer.draw_graph()

print("\nBalances:")
print(f"Alice's balance: {my_blockchain.get_balance('Alice')} coins")
print(f"Bob's balance: {my_blockchain.get_balance('Bob')} coins")
print(f"Charlie's balance: {my_blockchain.get_balance('Charlie')} coins")
