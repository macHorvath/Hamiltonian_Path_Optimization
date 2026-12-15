import os
os.system('cls')

import parser

import networkx as nx
import matplotlib.pyplot as plt

if __name__ == "__main__":
    while True:
        user_input = input("Enter your shape: ")
        if user_input.lower() == "quit":
            break
        print(f"You entered: {user_input}")
        try:
            G = parser.parse_graph(user_input)
            vertices = G.number_of_nodes()
            edges = G.number_of_edges()
        except ValueError:
            print("Invalid input. Please try again.")
            continue
        
        print(f"Graph: {G}")