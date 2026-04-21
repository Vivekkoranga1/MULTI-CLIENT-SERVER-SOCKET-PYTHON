import socket #using socket for making client and server
import threading #see we have done this earlier using single client link -https://github.com/Vivekkoranga1/socket-basics
#threading link - https://github.com/Vivekkoranga1/threading-python-basics
#now we are doing multiple client using threading  

HOST = socket.gethostbyname(socket.gethostname()) #it work only on same computer not on same computer because we are not usign "0.0.0.0"
PORT = 5050
FORMAT = "utf-8"
DISCONNECT = "exit"

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen(5)
print(f"[SERVER] IS LISTENING ON {HOST}:{PORT}")


def handle_connection(socket_object,addr):
    
    print(f"[SERVER] {addr} IS CONNECTED")
    
    while True:
        message = socket_object.recv(1024).decode(FORMAT)
        if not message or message.lower() == DISCONNECT:
            print(f"[DISCONNECTED] {addr}")
            break
        print(f"[{addr}] {message}")
        socket_object.send("[SERVER : Recived]".encode(FORMAT)) #i try to use input work but not good it can block one client because we have only one input terminal 
    
    socket_object.close()

def make_connection():
    conn,addr = server.accept()
    thread = threading.Thread(target=handle_connection,args=(conn,addr))
    thread.start()
    print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

while True:
    make_connection() 
        
