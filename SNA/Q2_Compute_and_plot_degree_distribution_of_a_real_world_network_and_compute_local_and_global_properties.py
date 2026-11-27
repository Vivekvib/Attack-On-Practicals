"""
Q2. Compute and plot the degree distribution of a real-world network.
    Also compute local and global properties of the network.

Real-world network used: Les Miserables character co-appearance network
(built into networkx, no download needed). You can swap in Zachary's Karate
Club (nx.karate_club_graph()) or load your own edge list:
    G = nx.read_edgelist("file.txt")

Install:  pip install networkx matplotlib numpy pandas
"""
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

# ---------- 1. Load real-world network ----------
G = nx.les_miserables_graph()                      # weighted, undirected
# G = nx.karate_club_graph()
print(f"Network: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges\n")

# ---------- 2. Degree distribution ----------
degrees = [d for _, d in G.degree()]
cnt = Counter(degrees)
ks = sorted(cnt)
pk = np.array([cnt[k] for k in ks]) / G.number_of_nodes()
ccdf = [sum(1 for d in degrees if d >= k) / len(degrees) for k in ks]

fig, ax = plt.subplots(1, 3, figsize=(16, 4.5))
ax[0].hist(degrees, bins=range(0, max(degrees) + 2), color="steelblue",
           edgecolor="black", align="left")
ax[0].set(title="Degree Histogram", xlabel="Degree k", ylabel="Number of nodes")

ax[1].loglog(ks, pk, "o", color="crimson")
ax[1].set(title="Degree Distribution P(k) (log-log)", xlabel="k", ylabel="P(k)")
ax[1].grid(True, which="both", ls=":")

ax[2].loglog(ks, ccdf, "s-", color="darkgreen")
ax[2].set(title="Complementary CDF (log-log)", xlabel="k", ylabel="P(K ≥ k)")
ax[2].grid(True, which="both", ls=":")
plt.tight_layout()
plt.savefig("Q2_degree_distribution.png", dpi=150)
plt.show()

# ---------- 3. Global properties ----------
Gu = nx.Graph(G)                                   # unweighted view
giant = Gu.subgraph(max(nx.connected_components(Gu), key=len)).copy()

global_props = {
    "Number of nodes": Gu.number_of_nodes(),
    "Number of edges": Gu.number_of_edges(),
    "Density": nx.density(Gu),
    "Average degree": np.mean(degrees),
    "Max degree": max(degrees),
    "Connected components": nx.number_connected_components(Gu),
    "Giant component size": giant.number_of_nodes(),
    "Diameter (giant comp.)": nx.diameter(giant),
    "Radius (giant comp.)": nx.radius(giant),
    "Avg shortest path length (giant comp.)": nx.average_shortest_path_length(giant),
    "Global clustering (transitivity)": nx.transitivity(Gu),
    "Average clustering coefficient": nx.average_clustering(Gu),
    "Degree assortativity": nx.degree_assortativity_coefficient(Gu),
}
print("=" * 55, "\nGLOBAL PROPERTIES\n" + "=" * 55)
for k, v in global_props.items():
    print(f"{k:<42}: {v:.4f}" if isinstance(v, float) else f"{k:<42}: {v}")

# ---------- 4. Local (node-level) properties ----------
local = pd.DataFrame({
    "degree": dict(Gu.degree()),
    "clustering": nx.clustering(Gu),
    "triangles": nx.triangles(Gu),
    "avg_neighbor_degree": nx.average_neighbor_degree(Gu),
    "closeness": nx.closeness_centrality(Gu),
    "betweenness": nx.betweenness_centrality(Gu),
})
print("\n" + "=" * 55, "\nLOCAL PROPERTIES (top 10 by degree)\n" + "=" * 55)
print(local.sort_values("degree", ascending=False).head(10).round(4))
local.to_csv("Q2_local_properties.csv")
print("\nSaved: Q2_local_properties.csv")
