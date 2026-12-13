def fill_graph(graph, region, start_line, start_column, num_lines, num_columns):
    if f"{start_line},{start_column}" not in graph:
        graph[f"{start_line},{start_column}"] = {}
    current_place = region[start_line][start_column]

    target_column = start_column
    target_line = start_line -1

    if f"{target_line},{target_column}" not in graph:
        graph[f"{target_line},{target_column}"] = {}

    if target_line != -1:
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

def dfs(graph, start_line, start_column, visited, shelter):
    base_node = f"{start_line},{start_column}"
    visited.add(base_node)
    found = False

    for node, point_value in graph[base_node].items():
        if node not in visited:
            node_line, node_column = node.split(",", 1)
            if point_value == "S":
                shelter[0] = (node_line, node_column)
                found = True
                break

            found = dfs(graph, node_line, node_column, visited, shelter)
            if found:
                break

    return found

def reverse_path(goal_node):
    path = []

    node = goal_node

    while node != node["parent"]:
        path.append(node)
        node = node["parent"]

    path.append(node)
    path.reverse()

    return path

def a_star(grid, robots):
    source_nodes = [
        {"line": robot[0], "column": robot[1], "f": 0, "g": 0, "h": 0, "parent": None}
        for robot in robots
    ]

    open_lists = []
    for source_node in source_nodes:
        source_node["parent"] = source_node

        open_lists.append([source_node])
    closed_lists = []

    size_open_lists = 0
    for open_list in open_lists:
        size_open_lists += len(open_list)
    while size_open_lists != 0:
        least_f_nodes = [open_list[0] for open_list in open_lists]
        for node in open_list:
            if node["f"] < least_f_node["f"]:
                least_f_node = node

        open_list.remove(least_f_node)

        if grid[least_f_node["line"]][least_f_node["column"]] == "S":
            return reverse_path(least_f_node)

        cadidates_to_next_node = [
            {"line": least_f_node["line"]-1, "column": least_f_node["column"], "f": 0, "g": 0, "h": 0, "parent": least_f_node},
            {"line": least_f_node["line"], "column": least_f_node["column"]-1, "f": 0, "g": 0, "h": 0, "parent": least_f_node},
            {"line": least_f_node["line"], "column": least_f_node["column"]+1, "f": 0, "g": 0, "h": 0, "parent": least_f_node},
            {"line": least_f_node["line"]+1, "column": least_f_node["column"], "f": 0, "g": 0, "h": 0, "parent": least_f_node},
        ]

        for candidate in cadidates_to_next_node:
            if (
                candidate["line"] == -1
                or candidate["line"] == len(grid)
                or candidate["column"] == -1
                or candidate["column"] == len(grid[0])
                or grid[candidate["line"]][candidate["column"]] == "#"
            ):
                continue

            candidate["g"] = least_f_node["g"] + abs(least_f_node["line"] - candidate["line"]) + abs(least_f_node["column"] - candidate["column"])
            candidate["h"] = abs(goal_line - candidate["line"]) + abs(goal_column - candidate["column"])

            candidate["f"] = candidate["g"] + candidate["h"]

            skip_candidate = False
            for node in open_list:
                if node["line"] == candidate["line"] and node["column"] == candidate["column"]:
                    if node["f"] > candidate["f"]:
                        node.update(candidate)

                    skip_candidate = True
                    break

            if skip_candidate:
                continue

            for node in closed_list:
                if node["line"] == candidate["line"] and node["column"] == candidate["column"]:
                    if node["f"] > candidate["f"]:
                        node.update(candidate)
                        closed_list.remove(node)
                        open_list.append(node)

                    skip_candidate = True
                    break

            if skip_candidate:
                continue

            open_list.append(candidate)

        closed_list.append(least_f_node)

        size_open_lists = 0
        for open_list in open_lists:
            size_open_lists += len(open_list)

    return None

def move_robots(region, robots, moves):
    ongoing_robots = [robot.copy() for robot in robots]
    for move in moves:
        for robot in ongoing_robots:
            if move == "R" and region[robot[0]][robot[1]+1] != "#":
                robot[1] += 1
            elif move == "D" and region[robot[0]+1][robot[1]] != "#":
                robot[0] += 1
            elif move == "L" and region[robot[0]][robot[1]-1] != "#":
                robot[1] -= 1
            elif move == "U" and region[robot[0]-1][robot[1]] != "#":
                robot[0] -= 1

    for robot in ongoing_robots:
        if robot[0] != robot[2] or robot[1] != robot[3]:
            return False

    return True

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

def path_to_instructions(path):
    lastNode = None
    moves = []
    for node in path:
        if lastNode == None:
            lastNode = node
            continue

        if node["line"] > lastNode["line"]:
            moves.append("D")
        elif node["line"] < lastNode["line"]:
            moves.append("U")
        elif node["column"] > lastNode["column"]:
            moves.append("R")
        elif node["column"] < lastNode["column"]:
            moves.append("L")

        lastNode = node

    return moves

for region in regions:
    graph = {}
    lines = len(region)
    columns = len(region[0])
    visited = set()
    robots = []
    for line in range(lines):
        for column in range(columns):
            if region[line][column] == "@":
                robots.append([line, column, None, None])
                fill_graph(graph, region, line, column, lines, columns)

    for robot in robots:
        shelter = [[]]
        dfs(graph, robot[0], robot[1], visited, shelter)
        robot[2] = int(shelter[0][0])
        robot[3] = int(shelter[0][1])

    for robot in robots:
        path = a_star(region, robot[0], robot[1], robot[2], robot[3])
        moves = path_to_instructions(path)
        print(moves)
        if move_robots(region, robots, moves):
            print(len(moves))

    break
