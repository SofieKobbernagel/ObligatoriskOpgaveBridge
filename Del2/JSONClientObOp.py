from socket import *
import json
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect(('localhost', 211))

while True: 
    # 1. Spørg efter metode
    method = input("Indtast metode (Random/Add/Subtract eller EXIT): ").strip()
    
    if method.lower() == "exit":
        exit_msg = json.dumps({"method": "EXIT"})
        clientSocket.send(exit_msg.encode())
        print("Lukker klienten.")
        break

    # 2. Spørg efter de to tal
    tal1 = int(input("Indtast Tal1: ").strip())
    tal2 = int(input("Indtast Tal2: ").strip())
    
    # 3. Pak i JSON-objekt
    request_obj = {
        "method": method,
        "Tal1": tal1,
        "Tal2": tal2
    }
    request_str = json.dumps(request_obj)

    # 4. Send til server
    clientSocket.send(request_str.encode())

    # 5. Modtag svar
    response = clientSocket.recv(1024).decode().strip()
    response_obj = json.loads(response)
    print("Svar fra server:", response_obj)

clientSocket.close()