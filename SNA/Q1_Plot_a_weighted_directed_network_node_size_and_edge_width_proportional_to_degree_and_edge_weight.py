"""
Q1. Plot a weighted directed network such that the node size and edge width
    is proportional to the degree and edge weight respectively.

Install:  pip install networkx matplotlib numpy
"""
import random
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

random.seed(42)
np.random.seed(42)

# ---------- 1. Build a weighted directed graph ----------
G = nx.gnp_random_graph(15, 0.2, seed=42, directed=True)
for u, v in G.edges():
    G[u][v]["weight"] = random.randint(1, 10)      # random weight 1..10

# (Alternative: build manually)
# G = nx.DiGraph()
# G.add_weighted_edges_from([(0,1,3),(1,2,5),(2,0,2),(2,3,8),(3,4,1)])

# ---------- 2. Node size  ∝ degree (in + out) ----------
degree = dict(G.degree())                          # total degree for DiGraph
node_sizes = [200 + 150 * degree[n] for n in G.nodes()]

# ---------- 3. Edge width ∝ weight ----------
weights = np.array([G[u][v]["weight"] for u, v in G.edges()])
edge_widths = 0.5 + 4.0 * weights / weights.max()

# ---------- 4. Plot ----------
pos = nx.spring_layout(G, seed=42, k=0.9)
fig, ax = plt.subplots(figsize=(10, 8))

nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color="skyblue",
                       edgecolors="black", ax=ax)
nx.draw_networkx_edges(G, pos, width=edge_widths, edge_color="gray",
                       arrows=True, arrowstyle="-|>", arrowsize=15,
                       connectionstyle="arc3,rad=0.12",
                       node_size=node_sizes, ax=ax)
nx.draw_networkx_labels(G, pos, font_size=9, ax=ax)
nx.draw_networkx_edge_labels(G, pos,
                             edge_labels=nx.get_edge_attributes(G, "weight"),
                             font_size=7, label_pos=0.3, ax=ax)

ax.set_title("Weighted Directed Network\n"
             "(node size ∝ degree, edge width ∝ edge weight)")
ax.axis("off")
plt.tight_layout()
plt.savefig("Q1_output.png", dpi=150)
plt.show()

print("Node : degree")
for n in sorted(degree, key=degree.get, reverse=True):
    print(f"  {n:>2} : {degree[n]}")
