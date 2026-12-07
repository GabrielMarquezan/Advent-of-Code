are_all_dead_sequences = False

def process_command(display_value: str, command: str) -> tuple[str, bool]:
    initial_displayed_value = display_value
    passed_threshold = False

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
        passed_threshold = True

    return display_value, passed_threshold


def test_command_matches_recursively(commands, commands_to_process, num_registered_commands, max_commands, numbers_set: set, dead_sequences: set, already_processed_sequences: dict[str, str]):
    are_all_dead_sequences = True
    for i in range(len(commands)):
        commands_to_process[num_registered_commands] = commands[i]
        if " ".join(commands_to_process[:num_registered_commands+1]) in dead_sequences:
            continue

        are_all_dead_sequences = False

        if num_registered_commands + 1 == max_commands:
            display_value = "0"
            idx_used_to_peding_commands = 0
            pending_commands = commands_to_process[:num_registered_commands + 1]

            for aux in range(num_registered_commands + 1):
                seq = commands_to_process[:num_registered_commands + 1 - aux]
                result = already_processed_sequences.get(" ".join(seq), None)
                if result:
                    display_value = str(result)
                    pending_commands = commands_to_process[num_registered_commands + 1 - aux:]
                    idx_used_to_peding_commands = num_registered_commands + 1 - aux

            for j, command in enumerate(pending_commands):
                display_value, passed_threshold = process_command(display_value, command)
                seq = " ".join(commands_to_process[:idx_used_to_peding_commands + j + 1])
                already_processed_sequences[seq] = display_value
                if passed_threshold:
                    dead_sequences.add(" ".join(commands_to_process[:idx_used_to_peding_commands + j + 1]))
                    break

            numbers_set.add(int(display_value))
        else:
            test_command_matches_recursively(commands, commands_to_process, num_registered_commands + 1, max_commands, numbers_set, dead_sequences, already_processed_sequences)    

    return are_all_dead_sequences

with open("input.txt") as fp:
    data = fp.read().strip().replace("[", "").replace("]", "")
    commands = data.split()

    already_processed_sequences: dict[str, str] = {}
    dead_sequences = set()
    numbers_set = set()
    numbers_set.add(0)

    for max_depth in range(1, 21):
        per_round_set = set()
        commands_to_process = list(" " * max_depth)
        are_all_dead_sequences = test_command_matches_recursively(commands, commands_to_process, 0, max_depth, per_round_set, dead_sequences, already_processed_sequences)
        numbers_set.update(per_round_set)
        print("Finalizou profundidade", max_depth)
        if are_all_dead_sequences:
            break

        if max_depth >= 2:
            already_processed_sequences = {
                seq: value
                for seq, value in already_processed_sequences.items()
                if len(seq.split(" ")) == max_depth
            }

    total = 0
    for number in numbers_set:
        total += int(number)
    
    print("total", total)
