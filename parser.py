import re
from unicodedata import name

import networkx as nx
import matplotlib.pyplot as plt

def _complete(*numbers):

    if len(numbers) == 1:
        return nx.complete_graph(numbers[0])
    return nx.complete_multipartite_graph(*numbers)

FAMILIES = {
    "k": (_complete, 0),
    "c": (nx.cycle_graph, 1),
    "p": (nx.path_graph, 1),
    "w": (nx.wheel_graph, 1),
    "q": (nx.hypercube_graph, 1),
    "s": (nx.star_graph, 1),
    "l": (nx.ladder_graph, 1),
    "g": (nx.grid_2d_graph, 2)
}

NAMED = {
    "petersen": nx.petersen_graph,
    "dodecahedron": nx.dodecahedral_graph,
    "tetrahedron": nx.tetrahedral_graph,
    "cube": nx.cubical_graph,
    "octahedron": nx.octahedral_graph,
    "icoshedron": nx.icosahedral_graph,
    "tutte": nx.tutte_graph
}

def _parse(s: str):
    letters = [char for char in s if char.isalpha()]
    name = ''.join(letters).lower()

    numbers = [char for char in s if char.isdigit()]

    if name in FAMILIES:
        function = FAMILIES[name][0]
        min = FAMILIES[name][1]

        if min <= len(numbers):
            print(f"Function: {function}, Min: {min}")
            return function(*[int(n) for n in numbers])
        else:
            print("Graph doesnt meet min number")
            return nx.empty_graph()
    
    elif name in NAMED:
        function = NAMED[name]

        return function()
    else:
        print("Graph isnt defined")
        return nx.empty_graph()

def parse_graph(text: str):
    plt.ion()
    
    G = _parse(text)
    plt.figure(figsize=(8, 8))
    nx.draw(G, with_labels=True)

    plt.show(block=False)
    plt.pause(0.1)

    G = nx.convert_node_labels_to_integers(G, label_attribute="orig")
    return G