import os
os.system('cls')

import networkx as nx
import matplotlib.pyplot as plt

D = nx.DiGraph()
D.add_nodes_from([1, 2, 3, 4, 5, 6])
D.add_edges_from([(1, 2), (2,1),(2,3),(3,4),(4,3),(2,5),(5,6),(5,3),(1,4)])

print("Number of vertices:", D.number_of_nodes())
print("Number of edges:", D.number_of_edges())

plt.figure(figsize=(8, 6))
nx.draw_networkx(D)

plt.show()