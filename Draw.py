import networkx as nx
import matplotlib.pyplot as plt


def load(tour, instance):
    load_tour = []
    for route in tour:
        distances = [instance.weight_edge(0, route[0])]
        loads = [instance.deliver[route[0]], instance.pickup[route[0]]]
        for node_pos in range(1, len(route)):
            distances.append(instance.weight_edge(route[node_pos - 1], route[node_pos]))
            loads.append(instance.pickup[route[node_pos]] + loads[-1])
            for i in range(node_pos + 1):
                loads[i] += instance.deliver[route[node_pos]]
        distances.append(instance.weight_edge(route[-1], 0))
        load_tour.append(loads)
    return [[f"{n:.2f}" for n in load_part] for load_part in load_tour]


def draw_graph(filename, instance, tour, cost=None, r=None):
    G = nx.DiGraph()
    with open(filename, 'r') as f:
        n, _, _, _ = list(map(int, f.readline().split()))
        i = 0
        while i <= n:
            G.add_node(i, pos=(list(map(int, f.readline().split()))[0:2]))
            i += 1
    loadt = load(tour, instance)
    j = 0
    if r is not None:
        tour = [tour[r]]
        j = r
    for route in tour:
        G.add_edge(0, route[0], weight=loadt[j][0])
        for i in range(1, len(route)):
            G.add_edge(route[i - 1], route[i], weight=loadt[j][i])
        G.add_edge(route[-1], 0, weight=loadt[j][-1])
        j += 1
    color = ['green'] + ['blue' for _ in range(1, n+1)]
    plt.text(-1, 0, 'Depot', color="green", fontweight='bold', fontsize=13)
    plt.text(-1, 2, 'Pick', color="red", fontweight='bold', fontsize=13)
    plt.text(-1, -2, 'Deliver', color="blue", fontweight='bold', fontsize=13)
    plt.text(-1, -4, f"Max weight: {instance.q}", fontweight='bold', fontsize=13)
    if cost is not None:
        plt.text(-1, -6, f"Cost: {cost}", color='purple', fontweight='bold', fontsize=13)

    nx.draw(G, nx.get_node_attributes(G, 'pos'), with_labels=True, node_size=700, node_color=color, font_size=8, font_weight='bold', edge_color='gray', width=1, arrowsize=20)

    nx.draw_networkx_edge_labels(G, nx.get_node_attributes(G, 'pos'), edge_labels=nx.get_edge_attributes(G, 'weight'),
                                 font_size=8, font_weight='bold')
    plt.show()
