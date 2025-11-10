from socket import socket, AF_INET, SOCK_DGRAM
import sys

my_socket = socket(AF_INET, SOCK_DGRAM)

host = sys.argv[1]
port = int(sys.argv[2])

while True:

    data = input().encode("utf8")

    if not data:
        my_socket.close()
        sys.exit(1)
        
    my_socket.sendto(data, (host, port))
    data, address = my_socket.recvfrom(1472)
    print(data.decode("utf8"))

