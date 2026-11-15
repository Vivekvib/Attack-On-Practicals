import networkx as nx
import matplotlib.pyplot as plt
import random

def simulate_sir_model(G, beta=0.3, gamma=0.1, steps=30, seed=42):
    random.seed(seed)
    # States: 0 = Susceptible, 1 = Infected, 2 = Recovered
    state = {node: 0 for node in G.nodes()}
    
    # Patient zero
    initial_infected = random.choice(list(G.nodes()))
    state[initial_infected] = 1
    
    history = {'S': [], 'I': [], 'R': []}
    
    for t in range(steps):
        s_count = list(state.values()).count(0)
        i_count = list(state.values()).count(1)
        r_count = list(state.values()).count(2)
        
        history['S'].append(s_count)
        history['I'].append(i_count)
        history['R'].append(r_count)
        
        new_states = state.copy()
        for node in G.nodes():
            if state[node] == 1:
                # Infect neighbors
                for neighbor in G.neighbors(node):
                    if state[neighbor] == 0 and random.random() < beta:
                        new_states[neighbor] = 1
                # Recover
                if random.random() < gamma:
                    new_states[node] = 2
        state = new_states
    return history

def simulate_si_model(G, beta=0.3, steps=30, seed=42):
    random.seed(seed)
    state = {node: 0 for node in G.nodes()}
    initial_infected = random.choice(list(G.nodes()))
    state[initial_infected] = 1
    
    history = {'S': [], 'I': []}
    for t in range(steps):
        history['S'].append(list(state.values()).count(0))
        history['I'].append(list(state.values()).count(1))
        
        new_states = state.copy()
        for node in G.nodes():
            if state[node] == 1:
                for neighbor in G.neighbors(node):
                    if state[neighbor] == 0 and random.random() < beta:
                        new_states[neighbor] = 1
        state = new_states
    return history

def run_diffusion_practical():
    # 1. Create a scale-free network (Barabási-Albert) representing a social network
    G = nx.barabasi_albert_graph(n=200, m=3, seed=42)
    
    # 2. Run Simulations
    steps = 40
    sir_res = simulate_sir_model(G, beta=0.3, gamma=0.15, steps=steps)
    si_res = simulate_si_model(G, beta=0.3, steps=steps)
    
    # 3. Plotting Results
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Plot SIR Model
    axes[0].plot(sir_res['S'], label='Susceptible (S)', color='blue', lw=2)
    axes[0].plot(sir_res['I'], label='Infected (I)', color='red', lw=2)
    axes[0].plot(sir_res['R'], label='Recovered (R)', color='green', lw=2)
    axes[0].set_title('SIR Epidemic Model Diffusion', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Time Steps', fontsize=12)
    axes[0].set_ylabel('Number of Nodes', fontsize=12)
    axes[0].legend()
    axes[0].grid(True, linestyle='--', alpha=0.6)
    
    # Plot SI Model
    axes[1].plot(si_res['S'], label='Susceptible (S)', color='blue', lw=2)
    axes[1].plot(si_res['I'], label='Infected (I)', color='red', lw=2)
    axes[1].set_title('SI Epidemic Model Diffusion', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Time Steps', fontsize=12)
    axes[1].set_ylabel('Number of Nodes', fontsize=12)
    axes[1].legend()
    axes[1].grid(True, linestyle='--', alpha=0.6)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_diffusion_practical()