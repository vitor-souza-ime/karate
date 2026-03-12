import networkx as nx
import matplotlib.pyplot as plt

# -----------------------------
# Carregar grafo do Karate Club
# -----------------------------
G = nx.karate_club_graph()

# -----------------------------
# Informações do grafo (CLI)
# -----------------------------
print("\n=== INFORMAÇÕES DO GRAFO ===")
print("Número de nós:", G.number_of_nodes())
print("Número de arestas:", G.number_of_edges())

# Grau de cada nó
print("\n=== GRAU DOS NÓS ===")
for node, degree in G.degree():
    print(f"Nó {node} -> Grau {degree}")

# -----------------------------
# Centralidade
# -----------------------------
degree_centrality = nx.degree_centrality(G)

print("\n=== CENTRALIDADE DE GRAU ===")
for node, value in degree_centrality.items():
    print(f"Nó {node} -> {value:.3f}")

# -----------------------------
# Comunidades (clubes)
# -----------------------------
print("\n=== CLUBE DE CADA MEMBRO ===")
for node in G.nodes(data=True):
    print(node)

# -----------------------------
# Visualização do grafo
# -----------------------------
plt.figure(figsize=(8,6))

pos = nx.spring_layout(G, seed=42)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color="lightblue",
    node_size=500,
    edge_color="gray"
)

plt.title("Grafo do Clube do Karatê")
plt.show()
