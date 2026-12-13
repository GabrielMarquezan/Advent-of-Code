def fill_graph(graph, region, start_line, start_column, num_lines, num_columns):
    if f"{start_line},{start_column}" not in graph:
        graph[f"{start_line},{start_column}"] = {}
    current_place = region[start_line][start_column]

    target_column = start_column
    target_line = start_line -1

    if f"{target_line},{target_column}" not in graph:
        graph[f"{target_line},{target_column}"] = {}

    if start_line != -1:
        place = region[target_line][target_column]
        if place != "#" and not graph.get(f"{target_line},{target_column}"):
            if place == "@":
                place = "."
            graph[f"{start_line},{start_column}"][f"{target_line},{target_column}"] = place
            graph[f"{target_line},{target_column}"][f"{start_line},{start_column}"] = current_place

            fill_graph(graph, region, target_line, target_column, num_lines, num_columns)

    target_line = start_line
    target_column = start_column-1

    if f"{target_line},{target_column}" not in graph:
        graph[f"{target_line},{target_column}"] = {}

    if target_column != -1:
        place = region[target_line][target_column]
        if place != "#" and not graph.get(f"{target_line},{target_column}"):
            if place == "@":
                place = "."
            graph[f"{start_line},{start_column}"][f"{target_line},{target_column}"] = place
            graph[f"{target_line},{target_column}"][f"{start_line},{start_column}"] = current_place

            fill_graph(graph, region, target_line, target_column, num_lines, num_columns)

    target_line = start_line + 1
    target_column = start_column

    if f"{target_line},{target_column}" not in graph:
        graph[f"{target_line},{target_column}"] = {}

    if target_line != num_lines:
        place = region[target_line][target_column]
        if place != "#" and not graph.get(f"{target_line},{target_column}"):
            if place == "@":
                place = "."
            graph[f"{start_line},{start_column}"][f"{target_line},{target_column}"] = place
            graph[f"{target_line},{target_column}"][f"{start_line},{start_column}"] = current_place

            fill_graph(graph, region, target_line, target_column, num_lines, num_columns)

    target_line = start_line
    target_column = start_column + 1

    if f"{target_line},{target_column}" not in graph:
        graph[f"{target_line},{target_column}"] = {}

    if target_column != num_columns:
        place = region[target_line][target_column]
        if place != "#" and not graph.get(f"{target_line},{target_column}"):
            if place == "@":
                place = "."
            graph[f"{start_line},{start_column}"][f"{target_line},{target_column}"] = place
            graph[f"{target_line},{target_column}"][f"{start_line},{start_column}"] = current_place

            fill_graph(graph, region, target_line, target_column, num_lines, num_columns)

def dfs(graph, start_line, start_column, visited, distance):
    base_node = f"{start_line},{start_column}"
    visited.add(base_node)
    found = False

    for node, point_value in graph[base_node].items():
        if node not in visited:
            node_line, node_column = node.split(",", 1)
            if point_value == "S":
                distance[0] += 1
                found = True
                break

            found = dfs(graph, node_line, node_column, visited, distance)
            if found:
                distance[0] += 1
                break

    return found

with open("input.txt", "r") as fp:
    lines = fp.read().split("\n")

regions = []
region = []
distances = []

for line in lines:
    if not line:
        regions.append(region)
        region = []
        continue
    region.append(line)

for region in regions:
    graph = {}
    lines = len(region)
    columns = len(region[0])
    visited = set()
    distance = 0
    robots = []
    for line in range(lines):
        for column in range(columns):
            if region[line][column] == "@":
                robots.append((line, column))
                fill_graph(graph, region, line, column, lines, columns)

    for robot in robots:
        robot_distance = [0]
        dfs(graph, robot[0], robot[1], visited, robot_distance)
        print("distance", robot_distance)
        distance += robot_distance[0]

    distances.append(distance)


total = 1
for d in distances:
    #print(distance)
    total *= d

print(total)
