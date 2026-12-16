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

    def walk(self, tau, alpha, beta):
        while True:
            choice = self.choose_next(tau, alpha, beta)
            if choice is None:
                break
            self.move(choice)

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
        count = 0
        neighbors = list(self.G.neighbors(vertex))
        for neighbor in neighbors:
            if neighbor not in self.visited:
                count += 1
        return 1/(count + 1) 

    def choose_next(self, tau, alpha, beta):
        options = self.options()
        if not options:
            return None
        
        current = self.path[-1]
        weights = []
        for option in options:
            value = (tau[current, option] ** alpha) * (self.heuristic(option) ** beta)
            weights.append(value)
        return random.choices(options, weights)[0]