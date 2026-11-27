"""
Q6. Simulate diffusion trends for different epidemic models and present
    results using appropriate visuals.

Models (network-based, discrete-time stochastic simulation):
    SI   : S -> I
    SIS  : S -> I -> S
    SIR  : S -> I -> R
    SEIR : S -> E -> I -> R
Also compares SIR spreading on ER / Small-World / Scale-free networks and
draws network snapshots at different time steps.

No extra library needed beyond networkx.
Install:  pip install networkx matplotlib numpy
"""
import random
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

SEED = 7
random.seed(SEED)
np.random.seed(SEED)

N = 500
BETA = 0.05      # infection probability per infected neighbour per step
GAMMA = 0.10     # recovery probability per step
SIGMA = 0.20     # E -> I probability per step (SEIR)
STEPS = 100
RUNS = 20        # average over several runs for smooth curves
INIT_INFECTED = 5


def simulate(G, model, beta=BETA, gamma=GAMMA, sigma=SIGMA, steps=STEPS,
             init=INIT_INFECTED, record_states=False):
    """Return dict of compartment counts over time (and optionally states)."""
    state = {n: "S" for n in G.nodes()}
    for n in random.sample(list(G.nodes()), init):
        state[n] = "I"

    comps = ["S", "E", "I", "R"]
    history = {c: [] for c in comps}
    snapshots = []

    for t in range(steps + 1):
        for c in comps:
            history[c].append(sum(1 for s in state.values() if s == c))
        if record_states:
            snapshots.append(dict(state))

        new_state = dict(state)
        for n in G.nodes():
            s = state[n]
            if s == "S":
                k = sum(1 for nb in G.neighbors(n) if state[nb] == "I")
                if k and random.random() < 1 - (1 - beta) ** k:
                    new_state[n] = "E" if model == "SEIR" else "I"
            elif s == "E" and random.random() < sigma:
                new_state[n] = "I"
            elif s == "I":
                if model == "SIR" or model == "SEIR":
                    if random.random() < gamma:
                        new_state[n] = "R"
                elif model == "SIS":
                    if random.random() < gamma:
                        new_state[n] = "S"
                # SI: stays infected forever
        state = new_state

    out = {c: np.array(v) for c, v in history.items()}
    return (out, snapshots) if record_states else out


def averaged(G, model, runs=RUNS):
    acc = None
    for _ in range(runs):
        h = simulate(G, model)
        acc = h if acc is None else {c: acc[c] + h[c] for c in acc}
    return {c: v / runs for c, v in acc.items()}


# ---------- 1. Network for the main experiment (scale-free) ----------
G = nx.barabasi_albert_graph(N, 3, seed=SEED)

# ---------- 2. Compare the four epidemic models ----------
models = ["SI", "SIS", "SIR", "SEIR"]
results = {m: averaged(G, m) for m in models}
t = np.arange(STEPS + 1)
col = {"S": "tab:blue", "E": "tab:orange", "I": "tab:red", "R": "tab:green"}

fig, axes = plt.subplots(2, 2, figsize=(13, 9), sharex=True, sharey=True)
for ax, m in zip(axes.ravel(), models):
    for c in ["S", "E", "I", "R"]:
        if m != "SEIR" and c == "E":
            continue
        if m in ("SI", "SIS") and c == "R":
            continue
        ax.plot(t, results[m][c], color=col[c], lw=2, label=c)
    ax.set_title(f"{m} model (β={BETA}, γ={GAMMA}" + (f", σ={SIGMA})" if m == "SEIR" else ")"))
    ax.set_xlabel("Time step"); ax.set_ylabel("Number of nodes")
    ax.legend(); ax.grid(alpha=0.3)
plt.suptitle(f"Epidemic models on a Barabási–Albert network (N={N}), mean of {RUNS} runs")
plt.tight_layout()
plt.savefig("Q6_epidemic_models.png", dpi=150)
plt.show()

# ---------- 3. Infected curves of all models together ----------
plt.figure(figsize=(8, 5))
for m in models:
    plt.plot(t, results[m]["I"], lw=2, label=m)
plt.xlabel("Time step"); plt.ylabel("Infected nodes")
plt.title("Infected population: SI vs SIS vs SIR vs SEIR")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("Q6_infected_comparison.png", dpi=150)
plt.show()

# ---------- 4. Effect of network topology on SIR ----------
topologies = {
    "Random (ER)":      nx.erdos_renyi_graph(N, 6 / (N - 1), seed=SEED),
    "Small-World (WS)": nx.watts_strogatz_graph(N, 6, 0.1, seed=SEED),
    "Scale-Free (BA)":  nx.barabasi_albert_graph(N, 3, seed=SEED),
}
plt.figure(figsize=(8, 5))
for name, g in topologies.items():
    r = averaged(g, "SIR")
    plt.plot(t, r["I"], lw=2, label=f"{name}  (peak={r['I'].max():.0f}, "
                                    f"final R={r['R'][-1]:.0f})")
plt.xlabel("Time step"); plt.ylabel("Infected nodes")
plt.title("SIR spread on different network topologies")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("Q6_topology_comparison.png", dpi=150)
plt.show()

# ---------- 5. Effect of infection rate β on SIR ----------
plt.figure(figsize=(8, 5))
for b in [0.01, 0.03, 0.05, 0.10]:
    acc = np.zeros(STEPS + 1)
    for _ in range(RUNS):
        acc += simulate(G, "SIR", beta=b)["I"]
    plt.plot(t, acc / RUNS, lw=2, label=f"β = {b}")
plt.xlabel("Time step"); plt.ylabel("Infected nodes")
plt.title("SIR: effect of infection probability β")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("Q6_beta_effect.png", dpi=150)
plt.show()

# ---------- 6. Network snapshots (SIR) ----------
_, snaps = simulate(G, "SIR", record_states=True)
pos = nx.spring_layout(G, seed=SEED, iterations=40)
colmap = {"S": "tab:blue", "E": "tab:orange", "I": "tab:red", "R": "tab:green"}
times = [0, 10, 20, 40, 70, 100]
fig, axes = plt.subplots(2, 3, figsize=(15, 9))
for ax, ts in zip(axes.ravel(), times):
    nx.draw_networkx_nodes(G, pos, node_size=18, ax=ax,
                           node_color=[colmap[snaps[ts][n]] for n in G.nodes()])
    nx.draw_networkx_edges(G, pos, alpha=0.05, ax=ax)
    ax.set_title(f"t = {ts}"); ax.axis("off")
from matplotlib.lines import Line2D
handles = [Line2D([0], [0], marker="o", ls="", color=colmap[k], label=lbl)
           for k, lbl in [("S", "Susceptible"), ("I", "Infected"), ("R", "Recovered")]]
fig.legend(handles=handles, loc="lower center", ncol=3)
plt.suptitle("SIR diffusion snapshots on the network")
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig("Q6_network_snapshots.png", dpi=150)
plt.show()
