from socket import *
import threading
import random
import json

serverPort = 211
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

def service(socket: socket):
    while True:
        raw = socket.recv(1024).decode().strip()
        if not raw:
            break
        try:
         message = json.loads(raw)
        except json.JSONDecodeError:
            socket.send(json.dumps({"status": "ERROR", "error": "Invalid JSON"}).encode())
            continue
        
        if message.get("command", "").upper() == "EXIT":
            break

        executeCommand(socket, message)
    
    socket.close()

def executeCommand(socket: socket, message: dict):
    command = message.get("command", "").lower().strip()
    numbers = message.get("numbers", [])

    if command == "random":
        Random(socket, numbers)
    elif command == "add":
        Add(socket, numbers)
    elif command == "subtract":
        Subtract(socket, numbers)
    else:
        socket.send(json.dumps({"status": "ERROR", "error": "Unknown command"}).encode())



def Random(socket: socket, numbers: list):
    result = random.randrange(int(numbers[0]), int(numbers[1]))
    socket.send(json.dumps({"status": "OK", "result": result}).encode())
    
   
def Add(socket: socket, numbers: list):
    result = (int(numbers[0]) + int(numbers[1]))
    socket.send(json.dumps({"status": "OK", "result": result}).encode())

def Subtract(socket: socket, numbers: list):
    result = (int(numbers[0]) - int(numbers[1]))
    socket.send(json.dumps({"status": "OK", "result": result}).encode())
    
while True:
 connectionSocket, addr = serverSocket.accept() 
 threading.Thread(target=service, args=(connectionSocket,)).start()