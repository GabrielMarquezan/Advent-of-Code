from multiprocessing import Pool

def process_command(display_value: str, command: str) -> str:
    initial_displayed_value = display_value

    if command.startswith("*"):
        command = command.replace("*", "")
        display_value = int(display_value) * int(command)
    elif command.startswith("/"):
        command = command.replace("/", "")
        display_value = int(int(display_value) / int(command))
    elif "->" in command:
        a, b = command.split("->", 1)
        display_value = display_value.replace(a, b)
    elif command == "oct":
        display_value = oct(int(display_value)).removeprefix("0o")
    elif command == "bksp":
        display_value = display_value[:-1] or "0"
    else:
        if display_value == "0":
            display_value = command
        else:
            display_value = f"{display_value}{command}"

    display_value = str(display_value)
    if len(display_value) > 4:
        display_value = initial_displayed_value

    return display_value


def test_command_matches_recursively(commands, commands_to_process, num_registered_commands, max_commands, numbers_set: set):
    for i in range(len(commands)):
        commands_to_process[num_registered_commands] = commands[i]

        if num_registered_commands + 1 == max_commands:
            display_value = "0"

            for command in commands_to_process[:num_registered_commands + 1]:
                display_value = process_command(display_value, command)

            numbers_set.add(int(display_value))
        else:
            test_command_matches_recursively(commands, commands_to_process, num_registered_commands + 1, max_commands, numbers_set)


def test_commands(commands, max_depth): 
    per_round_set = set()
    commands_to_process = list(" " * max_depth)
    test_command_matches_recursively(commands, commands_to_process, 0, max_depth, per_round_set)

    return per_round_set

if __name__ == "__main__":

    with open("input.txt") as fp:
        data = fp.read().strip().replace("[", "").replace("]", "")
        commands = data.split()

    numbers_set = set()
    numbers_set.add(0)

    with Pool(processes=10) as pool:
        args = [(commands, i) for i in range(1, 21)]
        per_round_sets = pool.starmap(test_commands, args)

        for round_set in per_round_sets:
            numbers_set.update(round_set)

    total = 0
    for number in numbers_set:
        total += int(number)

    print("total", total)