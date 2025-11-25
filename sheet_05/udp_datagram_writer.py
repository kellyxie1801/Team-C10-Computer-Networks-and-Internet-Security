import sys
from build_udp_packet import *
import json

path = sys.argv[1]

u_input = input()
user_input = json.loads(u_input)

s_port = user_input["source"]
d_port = user_input["destination"]
data = bytes.fromhex(user_input["data"])

with open(path, "wb") as file:

    file.write(build_udp_packet(s_port, d_port, data))



