import sys

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.widgets import Button, RadioButtons, Slider, TextBox

from colony import Colony
from parser import parse_graph

class App:
    def __init__(self):
        self.fig = plt.figure(figsize=(10, 7))
        self.ax_graph = self.fig.add_axes([0.15, 0.15, 0.55, 0.55])
        
        self.ax_curve = self.fig.add_axes([0.68, 0.6, 0.28, 0.3])

        graph_box = self.fig.add_axes([0.1, 0.04, 0.25, 0.05])
        self.txt = TextBox(graph_box, "Graph ", initial="K5")

        load_box = self.fig.add_axes([0.37, 0.04, 0.08, 0.05])
        self.btn_load = Button(load_box, "Load")
 
        step_box = self.fig.add_axes([0.47, 0.04, 0.08, 0.05])
        self.btn_step = Button(step_box, "Step")

        self.txt.on_submit(lambda txt: self.load())
        self.btn_load.on_clicked(lambda event: self.load())
        self.btn_step.on_clicked(lambda event: self.step())

        self.load()

    def draw(self):
        self.ax_graph.clear()

        pheromone_value = self.colony.tau.max()
        widths = []
        for u, v in self.G.edges():
            width = self.colony.tau[u][v]/pheromone_value
            width *= 6
            width += 0.5
            widths.append(width)
        nx.draw_networkx_edges(self.G, self.pos, ax = self.ax_graph, width=widths, edge_color="lightgray")
        
        path = self.colony.best_path
        best_path_edges = list(zip(path, path[1:]))
        if self.colony.solved:
            best_path_edges.append((path[-1], path[0]))
        nx.draw_networkx_edges(self.G, self.pos, edgelist=best_path_edges, edge_color="red", width= 3, ax=self.ax_graph)
        nx.draw_networkx_nodes(self.G, self.pos, ax = self.ax_graph)
        nx.draw_networkx_labels(self.G, self.pos, ax = self.ax_graph)

        self.ax_graph.axis("off")

        self.ax_curve.clear()
        self.ax_curve.plot(self.history)
        self.ax_curve.axhline(len(self.G), ls="--", color="gray")
        self.ax_curve.set_ylim(0, len(self.G) + 1)
        self.ax_curve.set_xlabel("iteration")
        self.ax_curve.set_ylabel("best # vertices visited")

    def load(self):
        graph_value = self.txt.text

        try:
            self.G = parse_graph(graph_value)
        except ValueError as err:
            print(err)
            return
        
        self.pos = nx.circular_layout(self.G)
        self.reset()

    def reset(self):
        self.colony = Colony(self.G,10, 1, 2, 0.5, 100, "cycle")
        self.history = []
        self.draw()
        self.fig.canvas.draw_idle()

    def step(self):
        if self.colony.solved:
            return 
        
        self.colony.step()
        self.history.append(len(self.colony.best_path)) 
        self.draw()
        self.fig.canvas.draw_idle()


if __name__ == "__main__":
    app = App()
    plt.show()