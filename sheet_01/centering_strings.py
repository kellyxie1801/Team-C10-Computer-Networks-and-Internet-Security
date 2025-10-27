def print_n_times(line:str, num:int) -> None:
    for n in range(int(num)):
        print(line, end = "")


def centering_strings(width: int, text: list[str]) -> str:
    for i in text:
        count = len(i)
        if (width-count)%2 == 0:
            print_n_times("\xb7", int((width-count)/2))
            print(i, end="")
            print_n_times("\xb7", int((width-count)/2))
            print()
        if (width-count)%2 == 1:
            print_n_times("\xb7", int((width-count)/2)+1)
            print(i, end="")
            print_n_times("\xb7", int((width-count)/2))
            print()




width = input()
text = []
for i in range(10000):
    lol = input()
    if lol == "END":
        break
    else:
        text.append(lol)

centering_strings(int(width), text)