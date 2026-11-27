"""
Q3. Generate three networks of 1000 nodes each using Random Network Model
    (Erdős–Rényi), Small World Network Model (Watts–Strogatz) and
    Preferential Attachment Model (Barabási–Albert) and compare their
    characteristics.

Install:  pip install networkx matplotlib numpy pandas
"""
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

N = 1000
SEED = 42

# ---------- 1. Generate the three networks (all with avg degree ≈ 10) ----------
G_er = nx.erdos_renyi_graph(N, p=10 / (N - 1), seed=SEED)          # Random
G_ws = nx.watts_strogatz_graph(N, k=10, p=0.1, seed=SEED)          # Small-world
G_ba = nx.barabasi_albert_graph(N, m=5, seed=SEED)                 # Pref. attach.

graphs = {"Random (ER)": G_er, "Small-World (WS)": G_ws, "Preferential Attachment (BA)": G_ba}

# ---------- 2. Characteristics ----------
def characteristics(G):
    giant = G.subgraph(max(nx.connected_components(G), key=len)).copy()
    deg = [d for _, d in G.degree()]
    return {
        "Nodes": G.number_of_nodes(),
        "Edges": G.number_of_edges(),
        "Avg degree": np.mean(deg),
        "Max degree": max(deg),
        "Degree std-dev": np.std(deg),
        "Density": nx.density(G),
        "Avg clustering": nx.average_clustering(G),
        "Transitivity": nx.transitivity(G),
        "Avg path length (giant)": nx.average_shortest_path_length(giant),
        "Diameter (giant)": nx.diameter(giant),
        "Giant component size": giant.number_of_nodes(),
        "Assortativity": nx.degree_assortativity_coefficient(G),
    }

table = pd.DataFrame({name: characteristics(G) for name, G in graphs.items()})
pd.set_option("display.width", 150)
print(table.round(4))
table.round(4).to_csv("Q3_comparison_table.csv")

# ---------- 3. Degree distributions ----------
fig, axes = plt.subplots(2, 3, figsize=(16, 8))
colors = ["tab:blue", "tab:green", "tab:red"]
for i, (name, G) in enumerate(graphs.items()):
    deg = [d for _, d in G.degree()]
    axes[0, i].hist(deg, bins=range(min(deg), max(deg) + 2), color=colors[i],
                    edgecolor="black", align="left")
    axes[0, i].set(title=f"{name}\nDegree histogram", xlabel="k", ylabel="count")

    c = Counter(deg)
    ks = sorted(c)
    axes[1, i].loglog(ks, [c[k] / N for k in ks], "o", color=colors[i])
    axes[1, i].set(title="P(k) log-log", xlabel="k", ylabel="P(k)")
    axes[1, i].grid(True, which="both", ls=":")
plt.tight_layout()
plt.savefig("Q3_degree_distributions.png", dpi=150)
plt.show()

# ---------- 4. Bar-chart comparison of key metrics ----------
metrics = ["Avg clustering", "Avg path length (giant)", "Max degree", "Diameter (giant)"]
fig, axes = plt.subplots(1, 4, figsize=(16, 4))
for ax, m in zip(axes, metrics):
    ax.bar(range(3), table.loc[m].values, color=colors, edgecolor="black")
    ax.set_xticks(range(3)); ax.set_xticklabels(["ER", "WS", "BA"])
    ax.set_title(m)
plt.tight_layout()
plt.savefig("Q3_metric_comparison.png", dpi=150)
plt.show()

# ---------- 5. Visualise the networks ----------
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
for ax, (name, G), col in zip(axes, graphs.items(), colors):
    pos = nx.spring_layout(G, seed=SEED, iterations=30)
    sizes = [8 + 3 * d for _, d in G.degree()]
    nx.draw_networkx_nodes(G, pos, node_size=sizes, node_color=col, alpha=0.8, ax=ax)
    nx.draw_networkx_edges(G, pos, alpha=0.08, ax=ax)
    ax.set_title(name); ax.axis("off")
plt.tight_layout()
plt.savefig("Q3_network_layouts.png", dpi=150)
plt.show()

print("""
INTERPRETATION
- ER : Poisson degree distribution, LOW clustering, short paths (~ln N / ln<k>).
- WS : HIGH clustering (ring lattice) + SHORT paths (a few shortcuts) -> small-world.
- BA : Power-law (scale-free) degree distribution with hubs, short paths,
       low clustering.
""")
