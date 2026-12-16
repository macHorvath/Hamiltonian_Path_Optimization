from ant import Ant

import numpy as np
import random

class Colony:
    def __init__(self, G, n_ants, alpha, beta, evaporation, Q, mode):
        self.G = G
        self.n_ants = n_ants
        self.alpha = alpha
        self.beta = beta
        self.evaporation = evaporation
        self.Q = Q
        self.mode = mode

        self.tau = np.ones((len(G), len(G)))
        self.best_path = []
        self.best_score = 0
        self.solved = False
        self.iteration = 0

    def step(self):
        self.iteration += 1
        round_best = []

        for i in range(self.n_ants):
            ant = Ant(self.G, random.randrange(len(self.G)), self.mode)
            path = ant.walk(self.tau, self.alpha, self.beta)
            if len(path) > len(round_best):
                round_best = path
            if ant.is_solution():
                self.solved = True
                self.best_path =  path
                self.best_score = len(path)
                return self.best_path, self.best_score
            
        if len(round_best) > len(self.best_path):
            self.best_path = round_best
            self.best_score = len(self.best_path)
        
        self.tau *= (1 - self.evaporation)
        value = self.Q * len(round_best) / len(self.G)
        for u, v in zip(round_best, round_best[1:]):
            self.tau[u, v] += value
            self.tau[v, u] += value
        return self.best_path, self.best_score

    def run(self, n_interactions):
        for _ in range(n_interactions):
            self.step()
            if self.solved == True:
                break
        return self.solved, self.interaction 