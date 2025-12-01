from struct import * 

def extract_data(data_message: bytes) -> tuple[int, bytes]:
    seq_num= unpack("!L", data_message[5:8])[0].decode("utf8")
    data = data_message[8:]
    return seq_num, data
