"""
Q5. Apply various community detection algorithms on a small real-world network
    (e.g. Karate club) and plot the communities revealed with different colors.
    Also compare the results of these algorithms using any two evaluation
    measures studied. Show the comparative results using bar plots.

Algorithms : Girvan-Newman, Greedy Modularity (CNM), Louvain,
             Label Propagation, Asynchronous Fluid, Spectral clustering (k=2)
Evaluation : (1) Modularity  (internal measure)
             (2) NMI vs. ground-truth ("Mr. Hi" / "Officer" split)  (external)
             (extra) ARI is also printed.

Install:  pip install networkx matplotlib numpy pandas scikit-learn scipy
"""
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms import community as nxcom
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score
from sklearn.cluster import SpectralClustering

SEED = 42

# ---------- 1. Karate club + ground truth ----------
G = nx.karate_club_graph()
nodes = list(G.nodes())
truth = [0 if G.nodes[n]["club"] == "Mr. Hi" else 1 for n in nodes]

# ---------- 2. Run algorithms (each returns list of sets) ----------
def girvan_newman_best(G):
    """Pick the Girvan-Newman level with maximum modularity."""
    best, best_q = None, -1
    for part in nxcom.girvan_newman(G):
        q = nxcom.modularity(G, part)
        if q > best_q:
            best, best_q = part, q
    return [set(c) for c in best]

def spectral(G, k=2):
    A = nx.to_numpy_array(G, nodelist=nodes)
    labels = SpectralClustering(n_clusters=k, affinity="precomputed",
                                random_state=SEED).fit_predict(A)
    return [{nodes[i] for i in range(len(nodes)) if labels[i] == c} for c in range(k)]

algorithms = {
    "Girvan-Newman":     girvan_newman_best(G),
    "Greedy Modularity": [set(c) for c in nxcom.greedy_modularity_communities(G)],
    "Louvain":           [set(c) for c in nxcom.louvain_communities(G, seed=SEED)],
    "Label Propagation": [set(c) for c in nxcom.asyn_lpa_communities(G, seed=SEED)],
    "Fluid (k=2)":       [set(c) for c in nxcom.asyn_fluidc(G, 2, seed=SEED)],
    "Spectral (k=2)":    spectral(G, 2),
}

def to_labels(comms):
    lab = {}
    for i, c in enumerate(comms):
        for n in c:
            lab[n] = i
    return [lab[n] for n in nodes]

# ---------- 3. Evaluate ----------
rows = []
for name, comms in algorithms.items():
    lab = to_labels(comms)
    rows.append({
        "Algorithm": name,
        "No. of communities": len(comms),
        "Modularity": nxcom.modularity(G, comms),
        "NMI": normalized_mutual_info_score(truth, lab),
        "ARI": adjusted_rand_score(truth, lab),
    })
res = pd.DataFrame(rows)
print(res.round(4).to_string(index=False))
res.round(4).to_csv("Q5_results.csv", index=False)

# ---------- 4. Plot communities in different colours ----------
pos = nx.spring_layout(G, seed=SEED)
palette = plt.cm.tab10.colors
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes = axes.ravel()

# ground truth first
nx.draw_networkx(G, pos, ax=axes[0], node_color=[palette[t] for t in truth],
                 node_size=300, edgecolors="black", font_size=8)
axes[0].set_title("Ground truth (club split)")

for ax, (name, comms) in zip(axes[1:], algorithms.items()):
    lab = to_labels(comms)
    nx.draw_networkx(G, pos, ax=ax, node_color=[palette[l % 10] for l in lab],
                     node_size=300, edgecolors="black", font_size=8)
    ax.set_title(f"{name}\n({len(comms)} communities, Q={nxcom.modularity(G, comms):.3f})")
for ax in axes:
    ax.axis("off")
axes[-1].axis("off")
plt.tight_layout()
plt.savefig("Q5_communities.png", dpi=150)
plt.show()

# ---------- 5. Bar plots of evaluation measures ----------
fig, ax = plt.subplots(1, 2, figsize=(14, 5))
colors = plt.cm.Set2.colors
for a, metric in zip(ax, ["Modularity", "NMI"]):
    bars = a.bar(res["Algorithm"], res[metric], color=colors[:len(res)], edgecolor="black")
    a.set_title(f"{metric} comparison")
    a.set_ylabel(metric)
    a.set_ylim(0, 1)
    a.tick_params(axis="x", rotation=30)
    for b, v in zip(bars, res[metric]):
        a.text(b.get_x() + b.get_width() / 2, v + 0.01, f"{v:.3f}", ha="center")
plt.tight_layout()
plt.savefig("Q5_comparison_bar_plots.png", dpi=150)
plt.show()
