import os
import sys
os.system('cls')

import parser
import recheck
from ant import Ant
from colony import Colony

import random
import networkx as nx
import matplotlib.pyplot as plt

if __name__ == "__main__":
    user_input = input("Enter your shape: ")
    try:
        G = parser.parse_graph(user_input)
        vertices = G.number_of_nodes()
        edges = G.number_of_edges()
    except ValueError:
        print("Invalid input. Please try again.")
        sys.exit()
    print(f"Graph: {G}")

    solved = 0
    iterations = 0
    for _ in range(30):
        colony = Colony(G, 10, 1, 2, 0.5, 100, "cycle")
        was_solved, iters = colony.run(50)
        if was_solved:
            solved += 1
            iterations += iters

    print(f"{solved} / 30")
    average = 0
    if solved > 0:
        average = iterations / solved 
        print(f"Average: {average}")
    else:
        print("Never solved")
