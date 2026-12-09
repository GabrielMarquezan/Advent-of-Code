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