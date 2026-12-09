passwd = ""

with open("input.txt", "r") as fp:
    lines = fp.readlines()

seed = lines[0].split()[-1]
passwd_start = int(lines[1].split()[-1]) + 100000000000000 - 1
passwd_len = int(lines[2].split()[-1])

def calc(passwd_start):
    target_idx = passwd_start
    i = 1
    while target_idx >= len(seed):
        target_idx = target_idx - i        
        i += 1
    i -= 1

    total_size = len(seed) + i * (i + 1) // 2

    print(target_idx)
        
    print("step", i)
    print("size", total_size)
    diff = passwd_start - total_size

    return  i - diff - 2

for i in range(passwd_len):
    start = passwd_start + i
    while start >= len(seed):
        last_start = start
        start = calc(start)
        if start < 0:
            print("antes", start)
            start = last_start
            print("depois", start)
            break


    passwd += seed[start]

print(passwd)