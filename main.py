import os
os.system('cls')

import parser
import recheck
import colony
from ant import Ant

import random
import networkx as nx
import matplotlib.pyplot as plt

if __name__ == "__main__":
    while True:
        user_input = input("Enter your shape: ")
        if(user_input == "quit"):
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


        mode = input("Enter your mode: ")
        counter = 0
        shortest_list = len(G) + 1
        longest_list = 0

        for num in range(1000):
            ant = Ant(G, random.randrange(len(G)), mode)
            ant.walk()

            if ant.is_solution():
                counter +=1
            length = len(ant.path)
            if length > longest_list:
                longest_list = length
            if length < shortest_list:
                shortest_list = length
        
        result = recheck.hamiltonian(G, mode)

        print(f"Count: {counter}/100")
        print(f"Shortest: {shortest_list}")
        print(f"Longest: {longest_list}")
        print(f"Hamiltonian cycle: {result}")