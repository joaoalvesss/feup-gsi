import matplotlib.pyplot as plt
import networkx as nx

# Create a directed graph
G = nx.DiGraph()

# Define IT system nodes and competitive forces nodes
it_systems = ["Analytics", "ERP", "CRM"]
competitive_forces = [
    "New Entrants", 
    "Suppliers", 
    "Buyers", 
    "Substitutes", 
    "Competitors"
]

# Add nodes to the graph with their colors
G.add_nodes_from(it_systems, color='lightblue')
G.add_nodes_from(competitive_forces, color='lightgreen')

# Add edges from IT systems to competitive forces they help address
edges = [
    ("Analytics", "Buyers"),
    ("Analytics", "Substitutes"),
    ("Analytics", "Competitors"),
    ("ERP", "Suppliers"),
    ("ERP", "New Entrants"),
    ("CRM", "Buyers"),
    ("CRM", "Competitors")
]
G.add_edges_from(edges)

# Get node colors based on attribute
node_colors = [G.nodes[node]['color'] for node in G.nodes]

# Set positions using circular_layout instead of spring_layout
pos = nx.circular_layout(G)

# Draw the graph
plt.figure(figsize=(10, 6))
nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=8500)
nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=20, edge_color='gray')
nx.draw_networkx_labels(G, pos, font_size=15, font_family="sans-serif", font_weight="bold")

# plt.title("IT Systems vs. Porter's Competitive Forces")
plt.axis("off")
plt.show()
