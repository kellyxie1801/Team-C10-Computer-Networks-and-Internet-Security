def decode_utf8(data: bytes) -> str:
    try:
        result = data.decode("utf8")
    except UnicodeError:
        result = "oh no!"
    return result

def replace_and_decode(data: bytes, position: int = 0, value: int =0x20) -> str:
    data_array = bytearray(data)
    data_array[position] = value
    return decode_utf8(data_array)
