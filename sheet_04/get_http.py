import sys
from build_get_request import build_get_request
from socket import*
from urllib.parse import urlparse

url = sys.argv[1]
o = urlparse(url)
host = o.hostname
port = o.port if o.port else 80

request = build_get_request(url)

socket =  socket(AF_INET, SOCK_STREAM)
socket.connect((host, port))

socket.sendall(request)

response_parts = []
while  True:
    r = socket.recv(1024)
    if r == b'':
        break
    response_parts.append(r)

socket.close()

response = b"".join(response_parts)

print(response.decode("utf-8"))