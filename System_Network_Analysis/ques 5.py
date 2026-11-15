import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.community import louvain_communities, girvan_newman, greedy_modularity_communities
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score

def run_community_detection_practical():
    # 1. Load the benchmark network (Zachary's Karate Club)
    G = nx.karate_club_graph()
    
    # Extract ground truth factions (Mr. Hi vs. Officer)
    ground_truth = []
    for node in G.nodes():
        club = G.nodes[node].get('club', 'Mr. Hi')
        ground_truth.append(0 if club == 'Mr. Hi' else 1)
        
    print(f"Loaded Karate Club: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges.\n")

    # 2. Apply Community Detection Algorithms
    # Algorithm 1: Louvain Community Detection
    louvain_sets = louvain_communities(G, seed=42)
    
    # Algorithm 2: Girvan-Newman (taking the first major split level)
    gn_generator = girvan_newman(G)
    gn_sets = tuple(next(gn_generator))
    
    # Algorithm 3: Greedy Modularity Maximization
    greedy_sets = greedy_modularity_communities(G)

    # Helper function to convert set of communities to a node-indexed label array
    def sets_to_labels(community_sets, num_nodes):
        labels = [0] * num_nodes
        for cluster_id, comm in enumerate(community_sets):
            for node in comm:
                labels[node] = cluster_id
        return labels

    louvain_labels = sets_to_labels(louvain_sets, G.number_of_nodes())
    gn_labels = sets_to_labels(gn_sets, G.number_of_nodes())
    greedy_labels = sets_to_labels(greedy_sets, G.number_of_nodes())

    # 3. Compare results using NMI and ARI against Ground Truth
    algorithms = {
        "Louvain": louvain_labels,
        "Girvan-Newman": gn_labels,
        "Greedy Modularity": greedy_labels
    }
    
    nmi_scores = []
    ari_scores = []
    algo_names = list(algorithms.keys())

    print("--- Evaluation Measures (vs Ground Truth) ---")
    for name, labels in algorithms.items():
        nmi = normalized_mutual_info_score(ground_truth, labels)
        ari = adjusted_rand_score(ground_truth, labels)
        nmi_scores.append(nmi)
        ari_scores.append(ari)
        print(f"{name:18s} | NMI: {nmi:.4f} | ARI: {ari:.4f}")

    # 4. Plotting: Side-by-side Network Community Graphs & Bar Plot Comparison
    fig = plt.figure(figsize=(16, 10))
    pos = nx.spring_layout(G, seed=42)

    # Subplot 1: Louvain
    ax1 = fig.add_subplot(2, 3, 1)
    nx.draw_networkx(G, pos, ax=ax1, node_color=louvain_labels, cmap=plt.cm.Set2, with_labels=True, node_size=500, font_color='white')
    ax1.set_title("Louvain Communities")
    ax1.axis('off')

    # Subplot 2: Girvan-Newman
    ax2 = fig.add_subplot(2, 3, 2)
    nx.draw_networkx(G, pos, ax=ax2, node_color=gn_labels, cmap=plt.cm.Set2, with_labels=True, node_size=500, font_color='white')
    ax2.set_title("Girvan-Newman Communities")
    ax2.axis('off')

    # Subplot 3: Greedy Modularity
    ax3 = fig.add_subplot(2, 3, 3)
    nx.draw_networkx(G, pos, ax=ax3, node_color=greedy_labels, cmap=plt.cm.Set2, with_labels=True, node_size=500, font_color='white')
    ax3.set_title("Greedy Modularity Communities")
    ax3.axis('off')

    # Subplot 4: Comparative Bar Plots for NMI and ARI
    ax4 = fig.add_subplot(2, 1, 2)
    x = range(len(algo_names))
    width = 0.35

    ax4.bar([i - width/2 for i in x], nmi_scores, width, label='NMI (Normalized Mutual Info)', color='#4c72b0')
    ax4.bar([i + width/2 for i in x], ari_scores, width, label='ARI (Adjusted Rand Index)', color='#dd8452')

    ax4.set_xlabel('Community Detection Algorithms', fontweight='bold', fontsize=12)
    ax4.set_ylabel('Score (0.0 to 1.0)', fontweight='bold', fontsize=12)
    ax4.set_title('Comparative Evaluation of Community Detection Algorithms', fontweight='bold', fontsize=14)
    ax4.set_xticks(list(x))
    ax4.set_xticklabels(algo_names, fontsize=11)
    ax4.set_ylim(0, 1.1)
    ax4.legend(fontsize=11)
    ax4.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_community_detection_practical()