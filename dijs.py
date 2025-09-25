class Graph:
    def __init__(self, size):
        self.adj_matrix = [[0] * size for _ in range(size)]
        self.size = size

    def add_edge(self, u, v, weight):
        # Convert 1-indexed to 0-indexed for internal storage
        u_idx = u - 1
        v_idx = v - 1
        if 0 <= u_idx < self.size and 0 <= v_idx < self.size:
            self.adj_matrix[u_idx][v_idx] = weight  # Directed graph

    def dijkstra(self, start_vertex, end_vertex):
        # Convert 1-indexed to 0-indexed for internal processing
        start_idx = start_vertex - 1
        end_idx = end_vertex - 1
        
        distances = [float('inf')] * self.size
        predecessors = [None] * self.size
        distances[start_idx] = 0
        visited = [False] * self.size

        for _ in range(self.size):
            min_distance = float('inf')
            u = None
            # Find unvisited vertex with minimum distance (ties broken by smallest index)
            for i in range(self.size):
                if not visited[i] and distances[i] < min_distance:
                    min_distance = distances[i]
                    u = i

            if u is None or u == end_idx:
                print(f"Breaking out of loop. Current vertex: {u + 1 if u is not None else None}")
                print(f"Distances: {distances}")
                break

            visited[u] = True
            print(f"Visited vertex: {u + 1}")

            #relaxing edges of visited vertex
            for v in range(self.size):
                if self.adj_matrix[u][v] != 0 and not visited[v]:
                    alt = distances[u] + self.adj_matrix[u][v]
                    if alt < distances[v]:
                        distances[v] = alt
                        predecessors[v] = u
                    elif alt == distances[v] and predecessors[v] is not None:
                        # Break ties by choosing predecessor with smaller index
                        if u < predecessors[v]:
                            predecessors[v] = u

        return distances[end_idx], self.get_path(predecessors, start_vertex, end_vertex), distances

    def get_path(self, predecessors, start_vertex, end_vertex):
        path = []
        current = end_vertex - 1  # Convert to 0-indexed
        while current is not None:
            path.insert(0, current + 1)  # Convert back to 1-indexed for display
            current = predecessors[current]
            if current is not None and current == start_vertex - 1:
                path.insert(0, start_vertex)
                break
        return path

    def get_path_distances(self, distances, path):
        """Get the cumulative distances from start to each vertex in the path"""
        path_distances = []
        for vertex in path:
            path_distances.append(distances[vertex - 1])
        return path_distances

def read_input_file(filename):
    """Read graph data from input file"""
    with open(filename, 'r') as file:
        lines = file.readlines()
    
    n = int(lines[0].strip())  # Total number of vertices
    start_vertex = int(lines[1].strip())  # Starting vertex
    goal_vertex = int(lines[2].strip())  # Goal vertex
    
    graph = Graph(n)
    
    # Read edges
    for i in range(3, len(lines)):
        line = lines[i].strip()
        if line:
            parts = line.split()
            u = int(parts[0])
            v = int(parts[1])
            weight = float(parts[2])
            graph.add_edge(u, v, weight)
    
    return graph, start_vertex, goal_vertex

# Main execution
graph, start, goal = read_input_file('input.txt')

print(f"Dijkstra's Algorithm, from vertex {start} to {goal}:\n")
distance, path, all_distances = graph.dijkstra(start, goal)
print(f"Path: {' -> '.join(map(str, path))}, Distance: {distance}")

# Get path distances and write to output file
path_distances = graph.get_path_distances(all_distances, path)

with open('output.txt', 'w') as f:
    f.write(' '.join(map(str, path)) + '\n')
    f.write(' '.join(map(str, path_distances)) + '\n')

print(f"\nOutput written to output.txt:")
print(f"Path vertices: {' '.join(map(str, path))}")
print(f"Path distances: {' '.join(map(str, path_distances))}")