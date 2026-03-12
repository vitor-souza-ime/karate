# Karate Club Graph em Python

Este projeto apresenta um exemplo simples de **análise de redes complexas** utilizando o clássico **Karate Club Graph** disponível na biblioteca NetworkX.

O exemplo demonstra:

* Criação do grafo do **Karate Club**
* Exibição de **informações no terminal (CLI)**
* Cálculo da **centralidade de grau**
* Visualização do **grafo utilizando Matplotlib**

O conjunto de dados do clube de karatê foi originalmente estudado por Wayne W. Zachary em 1977 para analisar relações sociais dentro de um clube que acabou se dividindo em dois grupos.

---

# Tecnologias Utilizadas

* Python
* NetworkX
* Matplotlib

---

# Instalação das Dependências

Instale as bibliotecas necessárias com:

```bash
pip install networkx matplotlib
```

---

# Código do Projeto

```python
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
```

---

# Saída no Terminal (CLI)

Exemplo de saída gerada pelo programa:

```
=== INFORMAÇÕES DO GRAFO ===
Número de nós: 34
Número de arestas: 78

=== GRAU DOS NÓS ===
Nó 0 -> Grau 16
Nó 1 -> Grau 9
Nó 2 -> Grau 10
...
```

O script também imprime:

* centralidade de cada nó
* grupo ao qual cada membro pertence

---

# Visualização do Grafo

O código gera um gráfico onde:

* **Nós** representam membros do clube
* **Arestas** representam relações sociais
* A posição dos nós é calculada com o algoritmo **Spring Layout**

---

# Estrutura do Grafo

Características do grafo:

* **34 nós**
* **78 arestas**
* Dois grupos principais de membros

Esse grafo é amplamente utilizado em estudos de:

* Redes complexas
* Detecção de comunidades
* Análise de centralidade
* Propagação de informação em redes

---

# Possíveis Extensões

Este exemplo pode ser expandido para incluir:

* Detecção de comunidades (Louvain ou Girvan-Newman)
* Distribuição de graus
* Lei de potência em redes
* Métricas adicionais de centralidade
* Análise de clustering

---

# Referências

Zachary, W. W. (1977).
An Information Flow Model for Conflict and Fission in Small Groups.
Journal of Anthropological Research.

---

# Licença

Este projeto é disponibilizado para fins educacionais e acadêmicos.
