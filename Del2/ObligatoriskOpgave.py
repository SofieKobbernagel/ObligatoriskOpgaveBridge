from socket import *
import threading
import random

serverPort = 210
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

def service(socket: socket):
    while True:
        message = socket.recv(1024).decode().strip()
        if message == '':
            break
        executeCommand(socket, message)
    
    socket.close()

def executeCommand(socket: socket, message):
    command = message.lower().strip()

    if command == "random":
        Random(socket)  # sender data-delen videre
    elif command == "add":
        Add(socket)
    elif command == "subtract":
        Subtract(socket)
    else:
        socket.send('error: Unknown command'.encode())



def Random(socket: socket):
   
   # 1. Send prompt tilbage
   socket.send('Input numbers\n'.encode())
    
   # 2. Vent på næste besked og vælg tilfældigt tal
   numbers = socket.recv(1024).decode().split(" ")
   randomnum = random.randrange(int(numbers[0]), int(numbers[1]))
 
   # 3. Svar tilbage
   socket.send(f'{randomnum}\n'.encode())
   
def Add(socket: socket):
   # 1. Send prompt tilbage 
   socket.send('Input numbers\n'.encode())
    
   # 2. Vent på næste besked og læg tal sammen
   numbers = socket.recv(1024).decode().split(" ")
   sum = int(numbers[0]) + int(numbers[1])
 
   # 3. Svar tilbage
   socket.send(f'{sum}\n'.encode())

def Subtract(socket: socket):
   # 1. Send prompt tilbage 
   socket.send('Input numbers\n'.encode())
    
   # 2. Vent på næste besked og træk tal fra hinanden
   numbers = socket.recv(1024).decode().split(" ")
   difference = int(numbers[0]) - int(numbers[1])
 
   # 3. Svar tilbage
   socket.send(f'{difference}\n'.encode())
    
while True:
 connectionSocket, addr = serverSocket.accept() 
 threading.Thread(target=service, args=(connectionSocket,)).start()