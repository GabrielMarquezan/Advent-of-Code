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

input_str = "abcde"
step = 1
while len(input_str) < passwd_end:
    if step == 12:
        break
    
    print("step:", step, input_str)
    input_str = extend_pass_word(input_str, step)
    step += 1

password = input_str[passwd_start-1:passwd_end-1]
print(password)
