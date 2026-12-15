import os

os.system('cls')

import networkx as nx
import matplotlib.pyplot as plt

D = nx.DiGraph()
D.add_nodes_from(["1.DOU Gate","2. 1000 Hall", "3. Needs Assessment", "4. Admin Buiding", "5. Staff Club", "6. Faculty of Computing", "7. Security Office", "8. Workshop"])
D.add_edges_from([("1.DOU Gate", "2. 1000 Hall"), ("2. 1000 Hall", "3. Needs Assessment"), ("3. Needs Assessment", "4. Admin Buiding"), ("4. Admin Buiding", "5. Staff Club"), ("5. Staff Club", "6. Faculty of Computing"), ("6. Faculty of Computing", "7. Security Office"), ("7. Security Office", "8. Workshop"), ("2. 1000 Hall", "8. Workshop"), ("3.Needs Assessment", "8. Workshop"), ("4. Admin Buiding", "7. Security Office"), ("5. Staff Club", "7. Security Office")])

print("Number of vertices:", D.number_of_nodes())
print("Number of edges:", D.number_of_edges())

plt.figure(figsize=(8, 6))
nx.draw_networkx(D, with_labels=True, arrows=False)

plt.show()