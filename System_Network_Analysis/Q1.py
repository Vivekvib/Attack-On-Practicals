import matplotlib.pyplot as plt
import networkx as nx

# Initialize a Directed Graph
G = nx.DiGraph()

# Define nodes
nodes = ['A', 'B', 'C', 'D', 'E', 'F']
G.add_nodes_from(nodes)

# Define weighted directed edges (source, target, weight)
weighted_edges = [
    ('A', 'B', 2.5),
    ('A', 'C', 5.0),
    ('B', 'C', 1.5),
    ('B', 'D', 4.0),
    ('C', 'D', 2.0),
    ('C', 'E', 6.0),
    ('D', 'E', 3.0),
    ('E', 'F', 4.5),
    ('F', 'A', 3.5),
    ('D', 'F', 1.0)
]

G.add_weighted_edges_from(weighted_edges)

# Calculate total degree (in-degree + out-degree) for each node
degrees = dict(G.degree())
node_sizes = [degrees[node] * 400 for node in G.nodes()]

# Extract edge weights for width sizing
weights = [G[u][v]['weight'] for u, v in G.edges()]
edge_widths = [w * 1.5 for w in weights]

# Set visual layout seed for reproducibility
pos = nx.spring_layout(G, seed=42)

# Create figure
plt.figure(figsize=(9, 7))

# Draw nodes with size proportional to degree
nx.draw_networkx_nodes(
    G, pos, 
    node_size=node_sizes, 
    node_color='skyblue', 
    edgecolors='navy', 
    linewidths=1.5
)

# Draw labels inside nodes
nx.draw_networkx_labels(G, pos, font_size=11, font_weight='bold')

# Draw edges with width proportional to edge weight
nx.draw_networkx_edges(
    G, pos, 
    width=edge_widths, 
    arrowsize=20, 
    arrowstyle='->', 
    edge_color='dimgray',
    connectionstyle='arc3,rad=0.1'
)

# Draw weight labels on edges
edge_labels = {(u, v): f"{d['weight']}" for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='darkred', font_size=10)

plt.title("Weighted Directed Network\n(Node size ∝ Degree, Edge width ∝ Weight)", fontsize=13, fontweight='bold')
plt.axis('off')
plt.tight_layout()
plt.show()