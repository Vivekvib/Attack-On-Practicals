import networkx as nx

def compute_top_l_centrality():    
    G = nx.karate_club_graph()
    
    print(f"Network loaded successfully!")
    print(f"Total Nodes: {G.number_of_nodes()} | Total Edges: {G.number_of_edges()}\n")
    
    try:
        L = int(input(f"Enter the number of top nodes to identify (L, max {G.number_of_nodes()}): "))
        if L <= 0 or L > G.number_of_nodes():
            print(f"Error: Please enter an integer between 1 and {G.number_of_nodes()}.")
            return
    except ValueError:
        print("Error: Invalid input. Please enter a valid integer.")
        return

    centrality_measures = {
        "Degree Centrality": nx.degree_centrality(G),
        "Betweenness Centrality": nx.betweenness_centrality(G),
        "Closeness Centrality": nx.closeness_centrality(G),
        "Eigenvector Centrality": nx.eigenvector_centrality(G, max_iter=1000)
    }

    print(f"\n========================================")
    print(f"        TOP {L} NODES BY CENTRALITY       ")
    print(f"========================================")
    
    for name, scores in centrality_measures.items():
        sorted_nodes = sorted(scores.items(), key=lambda item: item[1], reverse=True)
        top_l = sorted_nodes[:L]
        
        print(f"\n--- {name} ---")
        for rank, (node, score) in enumerate(top_l, 1):
            print(f"  {rank}. Node {node:2d} (Score: {score:.4f})")

if __name__ == "__main__":
    compute_top_l_centrality()