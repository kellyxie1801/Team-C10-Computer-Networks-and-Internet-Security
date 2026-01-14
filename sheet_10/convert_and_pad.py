def convert_and_pad(data: bytes, padding_length: int) -> int:
    res = int.from_bytes(data, "big")
    return(res << padding_length)
