from struct import * 

def extract_data(data_message: bytes) -> tuple[int, bytes]:
    seq_num= unpack("!L", data_message[4:8])[0]
    data = data_message[8:]
    return seq_num, data