from aoc.y2015.d07_logic_gate import parse_instruction
import networkx as nx

def part_one(text: str):
    lines = text.splitlines()
    G = nx.DiGraph()

    for line in lines:
        wire_inputs, wire_destination, edge_func = parse_instruction(line)
        if wire_inputs is None and edge_func is None:
            G.add_node(wire_destination)
            continue
        
        G.add_nodes_from([*wire_inputs, wire_destination])
        G.add_edges_from([(input, wire_destination) for input in wire_inputs], func=edge_func)

    return G
