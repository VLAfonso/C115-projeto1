from socket import *   
serverName = 'localhost'
serverPort = 3000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

# Recebe o enunciado da questão 1 do servidor
print(clientSocket.recv(1024).decode())

# Lê e envia a resposta da questão 1 ao servidor
resposta1 = input()
clientSocket.send(resposta1.encode())

# Recebe o enunciado da questão 2 do servidor
print(clientSocket.recv(1024).decode())

# Lê e envia a resposta da questão 2 ao servidor
resposta2 = input()
clientSocket.send(resposta2.encode())

# Recebe o resultado do servidor
print(clientSocket.recv(1024).decode())

#fecha a conexao
clientSocket.close()