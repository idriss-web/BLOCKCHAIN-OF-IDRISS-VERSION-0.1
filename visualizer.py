import matplotlib.pyplot as plt
import networkx as nx

class BlockchainVisualizer:
    def __init__(self, blockchain):
        self.blockchain = blockchain
        self.G = nx.DiGraph()

    def create_graph(self):
        for block in self.blockchain.chain:
            transaction_info = f"{block.sender} -> {block.receiver}\n{block.amount} coins"
            self.G.add_node(block.index, label=transaction_info)
            if block.index > 0:
                self.G.add_edge(block.index - 1, block.index)

    def draw_graph(self):
        pos = nx.spring_layout(self.G, seed=42)
        labels = nx.get_node_attributes(self.G, 'label')
        nx.draw(self.G, pos, with_labels=True, labels=labels, node_size=3000, node_color="skyblue", font_size=10, font_weight="bold", arrows=True)
        plt.title("Blockchain Visualization")
        plt.show()
