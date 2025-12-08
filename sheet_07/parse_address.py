def parse_address(address: str) -> bytes:
    blocks = address.split(".")
    numbers = []
    for i in blocks:
        numbers.append(int(i))
    return bytes(numbers)
