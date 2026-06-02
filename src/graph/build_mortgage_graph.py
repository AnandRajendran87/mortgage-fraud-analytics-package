import networkx as nx
import pandas as pd

def build_mortgage_graph(edges: pd.DataFrame) -> nx.Graph:
    graph = nx.Graph()
    for _, row in edges.iterrows():
        graph.add_edge(row["source"], row["target"], relationship=row.get("relationship", "linked"))
    return graph

def compute_mortgage_graph_features(graph: nx.Graph) -> dict:
    return {
        "node_count": graph.number_of_nodes(),
        "edge_count": graph.number_of_edges(),
        "connected_components": nx.number_connected_components(graph),
        "degree_centrality": nx.degree_centrality(graph)
    }
