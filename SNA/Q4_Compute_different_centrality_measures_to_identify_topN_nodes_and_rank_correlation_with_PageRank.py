"""
Q4. Compute different centrality measures to identify top-N nodes and compute
    rank correlation coefficient with the ranks obtained by PageRank method.

Network: Les Miserables (built-in). Change to karate club / your own if needed.
Rank correlation: Spearman's rho and Kendall's tau.

Install:  pip install networkx matplotlib numpy pandas scipy seaborn
"""
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from scipy.stats import spearmanr, kendalltau

TOP_N = 10

# ---------- 1. Load network ----------
G = nx.les_miserables_graph()
# G = nx.karate_club_graph()
G = nx.Graph(G)
print(f"Nodes: {G.number_of_nodes()}, Edges: {G.number_of_edges()}\n")

# ---------- 2. Centrality measures ----------
cent = {
    "Degree":      nx.degree_centrality(G),
    "Closeness":   nx.closeness_centrality(G),
    "Betweenness": nx.betweenness_centrality(G),
    "Eigenvector": nx.eigenvector_centrality(G, max_iter=1000),
    "Katz":        nx.katz_centrality(G, alpha=0.05, max_iter=1000),
    "Harmonic":    nx.harmonic_centrality(G),
    "PageRank":    nx.pagerank(G, alpha=0.85),
}
df = pd.DataFrame(cent)

# ---------- 3. Top-N nodes for each measure ----------
print(f"{'='*60}\nTOP-{TOP_N} NODES PER CENTRALITY MEASURE\n{'='*60}")
top_table = pd.DataFrame({m: df[m].sort_values(ascending=False).head(TOP_N).index.tolist()
                          for m in df.columns})
top_table.index = range(1, TOP_N + 1)
top_table.index.name = "Rank"
print(top_table.to_string())

# ---------- 4. Ranks (1 = most central) ----------
ranks = df.rank(ascending=False, method="average")

# ---------- 5. Rank correlation with PageRank ----------
rows = []
for m in df.columns:
    if m == "PageRank":
        continue
    rho, p_rho = spearmanr(ranks[m], ranks["PageRank"])
    tau, p_tau = kendalltau(ranks[m], ranks["PageRank"])
    overlap = len(set(top_table[m]) & set(top_table["PageRank"]))
    rows.append([m, rho, p_rho, tau, p_tau, overlap])

corr = pd.DataFrame(rows, columns=["Measure", "Spearman rho", "p (rho)",
                                   "Kendall tau", "p (tau)", f"Top-{TOP_N} overlap"])
print(f"\n{'='*60}\nRANK CORRELATION WITH PAGERANK\n{'='*60}")
print(corr.round(4).to_string(index=False))
corr.to_csv("Q4_rank_correlation.csv", index=False)

# ---------- 6. Plots ----------
fig, ax = plt.subplots(1, 2, figsize=(14, 4.5))
x = np.arange(len(corr))
ax[0].bar(x - 0.2, corr["Spearman rho"], 0.4, label="Spearman ρ", color="steelblue")
ax[0].bar(x + 0.2, corr["Kendall tau"], 0.4, label="Kendall τ", color="darkorange")
ax[0].set_xticks(x); ax[0].set_xticklabels(corr["Measure"], rotation=30)
ax[0].set_ylim(0, 1.05); ax[0].set_title("Rank correlation with PageRank")
ax[0].legend()

# Heatmap of rank-correlation between all measures
sp = ranks.corr(method="spearman")
im = ax[1].imshow(sp, cmap="viridis", vmin=0, vmax=1)
ax[1].set_xticks(range(len(sp))); ax[1].set_xticklabels(sp.columns, rotation=45, ha="right")
ax[1].set_yticks(range(len(sp))); ax[1].set_yticklabels(sp.index)
for i in range(len(sp)):
    for j in range(len(sp)):
        ax[1].text(j, i, f"{sp.iloc[i, j]:.2f}", ha="center", va="center",
                   color="white", fontsize=8)
ax[1].set_title("Spearman correlation between all centrality ranks")
plt.colorbar(im, ax=ax[1], fraction=0.046)
plt.tight_layout()
plt.savefig("Q4_rank_correlation.png", dpi=150)
plt.show()

# Network drawn with node size ∝ PageRank
pos = nx.spring_layout(G, seed=42)
plt.figure(figsize=(10, 8))
nx.draw_networkx_nodes(G, pos, node_size=[8000 * v for v in df["PageRank"]],
                       node_color=df["PageRank"], cmap="plasma", alpha=0.9)
nx.draw_networkx_edges(G, pos, alpha=0.2)
top_pr = df["PageRank"].sort_values(ascending=False).head(TOP_N).index
nx.draw_networkx_labels(G, pos, labels={n: n for n in top_pr}, font_size=8)
plt.title(f"Node size ∝ PageRank (top-{TOP_N} labelled)")
plt.axis("off"); plt.tight_layout()
plt.savefig("Q4_pagerank_network.png", dpi=150)
plt.show()
