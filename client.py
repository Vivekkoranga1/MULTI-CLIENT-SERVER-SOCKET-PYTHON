##You can have multiple client in multiple terminal but in same computer 

import socket

HOST = socket.gethostbyname(socket.gethostname())
PORT = 5050
FORMAT = "utf-8"
DISCONNECT = "exit"

# create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# connect to server
client.connect((HOST, PORT))
print("[CLIENT] Connected to server")

while True:
    # take input from client
    message = input("[CLIENT] : ")
    
    # send message
    client.send(message.encode(FORMAT))

    
    # exit condition
    if message.lower() == DISCONNECT:
        break
    
    response = client.recv(1024).decode(FORMAT)
    print(response)
    

# close connection
client.close()
print("[CLIENT] Disconnected")