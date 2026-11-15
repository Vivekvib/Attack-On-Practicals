import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter

G = nx.karate_club_graph()

print("Number of nodes:", G.number_of_nodes())
print("Number of edges:", G.number_of_edges())

degrees = dict(G.degree())
degree_counts = Counter(degrees.values())

print("\nDegree Distribution:")
for degree, count in sorted(degree_counts.items()):
    print(degree, ":", count)

plt.figure(figsize=(8, 5))
plt.bar(degree_counts.keys(), degree_counts.values(),
        color="steelblue", edgecolor="black")
plt.xlabel("Degree")
plt.ylabel("Number of Nodes")
plt.title("Degree Distribution")
plt.xticks(sorted(degree_counts.keys()))
plt.show()

degree_centrality = nx.degree_centrality(G)
clustering = nx.clustering(G)
betweenness = nx.betweenness_centrality(G)
closeness = nx.closeness_centrality(G)
eigenvector = nx.eigenvector_centrality(G, max_iter=1000)

print("\nNode Properties:")
print("Node Degree Clustering Betweenness Closeness Eigenvector")

for node in G.nodes():
    print(
        node,
        degrees[node],
        round(clustering[node], 4),
        round(betweenness[node], 4),
        round(closeness[node], 4),
        round(eigenvector[node], 4)
    )

print("\nGlobal Properties:")
print("Average Degree:",
      sum(dict(G.degree()).values()) / G.number_of_nodes())
print("Density:", nx.density(G))
print("Average Clustering:", nx.average_clustering(G))
print("Transitivity:", nx.transitivity(G))
print("Diameter:", nx.diameter(G))
print("Average Shortest Path:",
      nx.average_shortest_path_length(G))
print("Number of Triangles:",
      sum(nx.triangles(G).values()) // 3)
print("Degree Assortativity:",
      nx.degree_assortativity_coefficient(G))

print("\nTop 5 Nodes by Betweenness:")
for node, value in sorted(
        betweenness.items(),
        key=lambda x: x[1],
        reverse=True)[:5]:
    print(node, round(value, 4))