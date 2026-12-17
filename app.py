import sys

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.widgets import Button, RadioButtons, Slider, TextBox

from colony import Colony
from parser import parse_graph

class App:
    def __init__(self):
        self.fig = plt.figure(figsize=(10, 7))
        self.ax_graph = self.fig.add_axes([0.15, 0.15, 0.8, 0.8])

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

        nx.draw_networkx_edges(self.G, self.pos, ax = self.ax_graph)
        path = self.colony.best_path
        best_path_edges = list(zip(path, path[1:]))
        if self.colony.solved:
            best_path_edges.append((path[-1], path[0]))
        nx.draw_networkx_edges(self.G, self.pos, edgelist=best_path_edges, edge_color="red", width= 3, ax=self.ax_graph)
        nx.draw_networkx_nodes(self.G, self.pos, ax = self.ax_graph)
        nx.draw_networkx_labels(self.G, self.pos, ax = self.ax_graph)

        self.ax_graph.axis("off")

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
        self.draw()
        self.fig.canvas.draw_idle()

    def step(self):
        if self.colony.solved:
            return 
        
        self.colony.step()
        self.draw()
        self.fig.canvas.draw_idle()


if __name__ == "__main__":
    app = App()
    plt.show()