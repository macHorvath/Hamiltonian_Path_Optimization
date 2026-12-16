import numpy as np
import random

class Ant:
    def __init__(self, G, start, mode):
        self.G = G
        self.start = start
        self.mode = mode

        self.path = [start]
        self.visited = {start}

    def options(self):
        position = self.path[-1]
        neighbors = self.G.neighbors(position)

        posible_moves = [item for item in neighbors if item not in self.visited]

        return posible_moves
    
    def move(self, vertex):
        self.path.append(vertex)
        self.visited.add(vertex)

    def walk(self):
        while True:
            options = self.options()
            if not options:
                break
            self.move(random.choice(options))

        return self.path

    def is_solution(self):
        num_vertices = len(self.G)
        size_of_path = len(self.path)

        if num_vertices != size_of_path:
            return False
        if self.mode == "path":
            return True 
        return self.G.has_edge(self.path[-1], self.start)


    def heuristic(self, vertex):
        return None 

    def choose_next(self, tau, alpha, beta):
        return None