from socket import socket, AF_INET, SOCK_DGRAM
import sys

my_socket = socket(AF_INET, SOCK_DGRAM)

port = int(sys.argv[1])
my_socket.bind(("127.0.0.1", port))

while True:

    data, address = my_socket.recvfrom(1472)

    if not data:
        break

    print(data)

    my_socket.sendto(data, (address))

my_socket.close()
