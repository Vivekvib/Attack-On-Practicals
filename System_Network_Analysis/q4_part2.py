import networkx as nx
from scipy.stats import spearmanr

G = nx.karate_club_graph()

L = int(input("Enter L: "))

centralities = {
    "Degree Centrality": nx.degree_centrality(G),
    "Betweenness Centrality": nx.betweenness_centrality(G),
    "Closeness Centrality": nx.closeness_centrality(G),
    "Eigenvector Centrality": nx.eigenvector_centrality(G)
}

top_nodes = {}

print("\nPART A")

for name, scores in centralities.items():
    ranking = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_L = ranking[:L]
    top_nodes[name] = [node for node, score in top_L]

    print("\n" + name)
    for rank, (node, score) in enumerate(top_L, 1):
        print(rank, node, score)

pagerank = nx.pagerank(G)

pagerank_ranking = sorted(
    pagerank.items(),
    key=lambda x: x[1],
    reverse=True
)

pagerank_rank = {
    node: rank
    for rank, (node, score) in enumerate(pagerank_ranking, 1)
}

print("\nPAGERANK")

for rank, (node, score) in enumerate(pagerank_ranking[:L], 1):
    print(rank, node, score)

print("\nPART B")

for name, scores in centralities.items():
    ranking = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    centrality_rank = {
        node: rank
        for rank, (node, score) in enumerate(ranking, 1)
    }

    nodes = [node for node, score in ranking[:L]]

    r1 = [centrality_rank[node] for node in nodes]
    r2 = [pagerank_rank[node] for node in nodes]

    rho, p = spearmanr(r1, r2)

    print(name)
    print("Spearman Rank Correlation:", round(rho, 4))
    print("P-value:", round(p, 4))