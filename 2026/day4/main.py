def test_by_set(string):
    set_string = set(string)
    if (
        len(set_string) == 1
        or (len(set_string) == 2 and "?" in set_string)
    ):
        return 1

    return 0

def main():
    with open("input.txt", "r") as fp:
        codes = [fp.read().replace("\n", "")] #fp.readlines()

    counter = 0

    for code in codes:
        code = code.strip()
        if test_by_set(code) == 1:
            counter += 1
            print(code, 1)
            continue

        for split_size in range(1, len(code) + 1):
            last_idx = 0
            parts = []

            div = len(code) // split_size
            rest = len(code) % split_size

            for i in range(div):
                parts.append(code[last_idx:last_idx+split_size])
                last_idx += split_size

            if rest != 0:
                parts.append(code[last_idx:])

            if len(parts) > 1:
                diff = len(parts[-2]) - len(parts[-1])
                if diff != 0:
                    parts[-1] += parts[-2][len(parts[-1]):]

            not_seq = False


            for i in range(len(parts) - 1):
                for k in range(i + 1, len(parts)):
                    for j in range(split_size):
                        if (
                            parts[i][j] == "?"
                            or parts[k][j] == "?"
                        ):
                            continue

                        if parts[i][j] != parts[k][j]:
                            not_seq = True
                            break
                    if not_seq:
                        break
                if not_seq:
                    break


            if not not_seq:
                counter += len(parts[0])
                print(code, len(parts[0]))
                break

    return counter

if __name__ == "__main__":
    print(main())
