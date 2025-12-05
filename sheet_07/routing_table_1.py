routing_table = [
    {'prefix': b'\x61\x62\x00\x00', 'length': 16, 'route': 'interface_a'},  # 97.98.0.0/16
    {'prefix': b'\x01\x01\x00\x00', 'length':  8, 'route': 'interface_b'},  # 1.1.0.0/8
    {'prefix': b'\x01\x01\x00\xF0', 'length': 29, 'route': 'interface_c'},  # 1.1.0.240/29
    {'prefix': b'\x00\x00\x00\x00', 'length':  0, 'route': 'default'},      # 0.0.0.0/0
    {'prefix': b'\x7f\x00\x00\x00', 'length':  8, 'route': 'lo'},           # 127.0.0.0/8
]
