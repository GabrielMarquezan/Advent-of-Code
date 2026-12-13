traces_that_connect_to = {
    "top": {
        "left": "J",
        "right": "L",
        "bottom": "|"
    },
    "right": {
        "left": "-",
        "top": "L",
        "bottom": "F",
    },
    "left": {
        "right": "-",
        "top": "J",
        "bottom": "7",
    },
    "bottom": {
        "top": "|",
        "left": "7",
        "right": "F"
    }
}


top_traces = ["-", "F", "7"]
left_side_traces = ["|", "F", "L"]
right_side_traces = ["|", "7", "J"]
bottom_traces = ["-", "J", "L"]

def find_all_corners(grid, max_line: int, max_column: int):
    corners = []
    for line in range(max_line + 1):
        for column in range(max_column + 1):
            is_obstruction = set()
            left = "#"
            if column - 1 >= 0:
                left = grid[line][column-1]

            if left == "#":
                is_obstruction.add("left")
                print("LEFT IS OBSTRUCTION")

            right = "#"
            if column + 1 <= max_column:
                right = grid[line][column+1]

            print("RIGHT", right)

            if right == "#":
                is_obstruction.add("right")
                print("RIGHT IS OBSTRUCTION")

            top = "#"
            if line - 1 >= 0:
                top = grid[line-1][column]

            if top == "#":
                is_obstruction.add("top")
                print("TOP IS OBSTRUCTION")

            bottom = "#"
            if line + 1 <= max_line:
                bottom = grid[line+1][column]

            if bottom == "#":
                is_obstruction.add("bottom")
                print("BOTTOM IS OBSTRUCTION")

            if len(is_obstruction) == 2:
                corners.append((line, column))

    return corners


def discover_trace(grid: list[list[str]], line: int, column: int, max_line: int, max_column: int):
    placeholder = grid[line][column]
    if placeholder != ".":
        return

    connections = set()
    is_obstruction = set()
    is_undefined = set()

    left = "#"
    if column - 1 >= 0:
        left = grid[line][column-1]

    if left == ".":
        is_undefined.add("left")
    elif left not in traces_that_connect_to["right"].values():
        is_obstruction.add("left")

    right = "#"
    if column + 1 <= max_column:
        right = grid[line][column+1]


    if right == ".":
        is_undefined.add("right")
    elif right not in traces_that_connect_to["left"].values():
        is_obstruction.add("right")

    top = "#"
    if line - 1 >= 0:
        top = grid[line-1][column]

    if top == ".":
        is_undefined.add("top")
    elif top not in traces_that_connect_to["bottom"].values():
        is_obstruction.add("top")

    bottom = "#"
    if line + 1 <= max_line:
        bottom = grid[line+1][column]

    if bottom == ".":
        is_undefined.add("bottom")
    elif bottom not in traces_that_connect_to["top"].values():
        is_obstruction.add("bottom")

    print("OBSTRUÇÕES", is_obstruction)

    connections = {"right", "left", "top", "bottom"} - is_obstruction

    if len(connections) <= 1:
       return
    elif len(connections) > 2:
       defined = connections - is_undefined
       if len(defined) == 2:
           connections = defined
       elif len(defined) < 2:
           return


    trace1 = connections.pop()
    trace2 = connections.pop()

    trace = traces_that_connect_to[trace1][trace2]
    grid[line][column] = trace

    return trace

def count_undefined(grid, max_line, max_column):
    count = 0
    for line in range(max_line+1):
        for column in range(max_column+1):
            if grid[line][column] == ".":
                count += 1

    return count

def follow_trace(grid, init_line, init_column, max_line, max_column):
    current_line = init_line
    current_column = init_column
    last_line = -1
    last_column = -1
    intermed_line = -1
    intermed_column = -1
    while True:
        intermed_line = current_line
        intermed_column = current_column
        trace = grid[current_line][current_column]
        if trace == "|":
            current_line += 1 if current_line > last_line else -1
        elif trace == "-":
            current_column += 1 if current_column > last_column else -1
        elif trace == "F":
            if current_column < last_column:
               current_line += 1
            else:
                current_column += 1
        elif trace == "7":
            if current_column > last_column:
               current_line += 1
            else:
                current_column -= 1
        elif trace == "L":
            if current_line > last_line:
                current_column += 1
            else:
                current_line -= 1
        elif trace == "J":
            if current_line > last_line:
                current_column -= 1
            else:
                current_line -= 1
        else:
            if last_line > current_line:
                if current_column != num_columns -1:



        last_line = intermed_line
        last_column = intermed_column



time_to_print = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

with open("input.txt", "r") as fp:
    lines = fp.read().split("\n")[:-1]
    num_lines = len(lines)
    grid = []
    for i in range(num_lines):
        grid.append(list(lines[i]))

    num_columns = len(grid[0])

    for line in range(num_lines):
        line_str = ""
        for column in range(num_columns):
            line_str += grid[line][column]
        print(line_str)

    total_time = 0

    corners = find_all_corners(grid, num_lines-1, num_columns-1)

    for line, column in corners:
        discover_trace(grid, line, column, num_lines-1, num_columns-1)

    for column in range(num_columns):
        discover_trace(grid, 0, column, num_lines-1, num_columns-1)

    for line in range(num_lines):
        discover_trace(grid, line, 0, num_lines-1, num_columns-1)
        discover_trace(grid, line, num_columns-1, num_lines-1, num_columns-1)

    for column in range(num_columns):
        discover_trace(grid, num_lines-1, column, num_lines-1, num_columns-1)


    for line in range(num_lines):
        line_str = ""
        for column in range(num_columns):
            line_str += grid[line][column]
        print(line_str)


    current_count = count_undefined(grid, num_lines-1, num_columns-1)
    last_count = 0

    while last_count != current_count:
        for line in range(num_lines):
            for column in range(num_columns):
                trace = discover_trace(grid, line, column, num_lines-1, num_columns-1)

        for line in range(num_lines-1, 0, -1):
            for column in range(num_columns):
                trace = discover_trace(grid, line, column, num_lines-1, num_columns-1)

        for line in range(num_lines):
            for column in range(num_columns-1, 0, -1):
                trace = discover_trace(grid, line, column, num_lines-1, num_columns-1)

        for line in range(num_lines-1, 0, -1):
            for column in range(num_columns-1, 0, -1):
                trace = discover_trace(grid, line, column, num_lines-1, num_columns-1)

        last_count = current_count
        current_count = count_undefined(grid, num_lines-1, num_columns-1)

    for line in range(num_lines):
        line_str = ""
        for column in range(num_columns):
            if grid[line][column] != "#" and grid[line][column] != ".":
                total_time += time_to_print[grid[line][column]] * (1 + line + 1000 * column)
            line_str += grid[line][column]
        print(line_str)

    already_visited = set()
    for line in range(num_lines):
        for column in range(num_columns):
            point_str = f"{line} {column}"
            if point_str in already_visited:
                continue
            already_visited.add(point_str)




    print("TEMPO", total_time)
