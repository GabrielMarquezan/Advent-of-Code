def extend_pass_word(input: str, step: int):
    start_idx = step - 1
    end_idx = start_idx+step
    reversed_string = list(input[start_idx:end_idx])
    reversed_string.reverse()
    reversed_string = "".join(reversed_string)
    return input + reversed_string

with open("input.txt", "r") as fp:
    lines = fp.readlines()

seed = lines[0].split()[-1]
passwd_start = int(lines[1].split()[-1])
passwd_len = int(lines[2].split()[-1])
passwd_end = passwd_start + passwd_len

input_str = seed
step = 1

seed_base = {
    "a": 0,
    "b": 1,
    "c": 2,
    "d": 3,
    "e": 4,
}

last = seed
while step <= 9:
    input_str = extend_pass_word(input_str, step)
    print(f"{step}:", " ".join([str(seed_base[char]) for char in input_str.removeprefix(last)]))
    last = input_str
    step += 1
