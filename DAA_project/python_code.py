import heapq
from collections import defaultdict

# ----------------------------
# Graph Definition
# ----------------------------

graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'E'],
    'C': ['B'],
    'D': ['A', 'E'],
    'E': ['B', 'D']
}

# ----------------------------
# Dijkstra Shortest Path
# ----------------------------

def dijkstra(graph, start):

    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0
    pq = [(0, start)]

    while pq:
        dist, current = heapq.heappop(pq)

        for neighbor in graph[current]:
            new_dist = dist + 1

            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))

    return previous


# ----------------------------
# Find Next Hop
# ----------------------------

def get_next_hop(prev, start, destination):

    node = destination

    while prev[node] != start:
        node = prev[node]

    return node


# ----------------------------
# Stateless Forwarding
# ----------------------------

def forward_packet(node, destinations):

    if node in destinations:
        print(f"{node} received packet")
        destinations.remove(node)

    if not destinations:
        return

    prev = dijkstra(graph, node)

    next_hops = defaultdict(list)

    for d in destinations:
        hop = get_next_hop(prev, node, d)
        next_hops[hop].append(d)

    for hop in next_hops:
        header = next_hops[hop]
        print(f"{node} -> {hop} | HEADER = {header}")
        forward_packet(hop, header.copy())


# ----------------------------
# Simulation
# ----------------------------

source = 'A'
destinations = ['C', 'D', 'E']

print("Simulation Start\n")
print(f"Source: {source}")
print(f"Destinations: {destinations}\n")

forward_packet(source, destinations.copy())

print("\nSimulation Complete")