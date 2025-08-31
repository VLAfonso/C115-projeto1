from socket import *  

serverPort = 3000
serverSocket = socket(AF_INET, SOCK_STREAM)
# Atribui a porta ao socket criado
serverSocket.bind(('', serverPort))    
# Aceita conexoes com no máx um cliente na fila 
serverSocket.listen(1)

print('O servidor está pronto para receber!')
while True:
	connectionSocket, addr = serverSocket.accept() 

    # Enviar questão 1 para o cliente
	connectionSocket.send('Responda as seguintes questões com a letra correspondente a alternativa correta:\n' \
    '\nQuestão 1 - Qual o nome do cachorro da Mônica de Turma da Mônica?\n' \
    'a-)Bidu \nb-)Floquinho \nc-)Mingau \nd-)Monicão'.encode())
	# Receber resposta da questão 1
	resposta1 = connectionSocket.recv(1024).decode()
	
    # Enviar questão 2 para o cliente
	connectionSocket.send('\nQuestão 2 - Qual a raça do Scooby-Doo?\n' \
    'a-)Labrador \nb-)Dogue Alemão \nc-)Doberman \nd-)Pastor Alemão'.encode())
	# Receber resposta da questão 2
	resposta2 = connectionSocket.recv(1024).decode()
	
    # Verificar respostas
	acertos = 0
	if (resposta1 == 'd'):
		verificacao1 = 'Resposta correta! Monicão é o cachorro da Mônica.'
		acertos += 1
	else:
		verificacao1 = 'Resposta incorreta! Monicão é o cachorro da Mônica.'
	if (resposta2 == 'b'):
		verificacao2 = 'Resposta correta! Dogue Alemão é a raça do Scooby-Doo.'
		acertos += 1
	else:
		verificacao2 = 'Resposta incorreta! Dogue Alemão é a raça do Scooby-Doo.'
		
    # Mostrar acertos e erros do usuário
	connectionSocket.send(f'\nVocê acertou {acertos} {'questão' if acertos == 1 else 'questões'} e errou {2-acertos} {'questão' if (2-acertos) == 1 else 'questões'}!\n' \
    f'Questão 1: {verificacao1}\n' \
    f'Questão 2: {verificacao2}'.encode())
	connectionSocket.close()