#  Projeto 1 de C115 - Programa Cliente Servidor
Repositório destinado ao projeto 1 da disciplina C115 - Conceitos e Tecnologias para Dispositivos Conectados.  
O objetivo do projeto é responder nove questões teóricas e desenvolver um programa cliente servidor para a responder duas questões de múltipla escolha.

# Questões Teóricas
As questões teóricas e suas respectivas respostas se encontram no arquivo `ListaExercicios_VLA.pdf`.

# Programa Cliente Servidor

## :black_nib: Descrição
O programa é dividido em dois scripts em python, `servidor.py` e `cliente.py`, que envia duas questões em sequência de múltipla escolha para um cliente após este se conectar. O cliente responde às questões e o servidor retorna com a quantidade de acertos e erros e quais foram os resultados em cada uma das questões.

## :pencil: Questões
O tema definido para as questões foi _Cachorros de Animações_.  
Dessa forma, foram formuladas as seguintes questões:  
1. Qual o nome do cachorro da Mônica de Turma da Mônica?
    - a-) Bidu
    - b-)Floquinho
    - c-)Mingau
    - d-)Monicão
2. Qual a raça do Scooby-Doo?
    - a-)Labrador 
    - b-)Dogue Alemão 
    - c-)Doberman 
    - d-)Pastor Alemão

## :rocket: Execução
1. Clonar o repositório e acessar a pasta correspondente
```bash
git clone https://github.com/VLAfonso/C115-projeto1.git
cd C115-projeto1
```
2. Iniciar o servidor
```bash
python servidor.py
```
Caso a conexão ocorra de forma correta, deve ser apresentada no terminal a seguinte mensagem :
```bash
O servidor está pronto para receber!
```
Permaneça com o terminal aberto para manter a conexão.

3. Iniciar o cliente  
Abra um outro terminal, ainda na pasta `C115-projeto1`, e inicie o cliente:
    ```bash
    python cliente.py
    ```
    Será apresentada a primeira questão:
    ```bash
    Responda as seguintes questões com a letra correspondente a alternativa correta:

    Questão 1 - Qual o nome do cachorro da Mônica de Turma da Mônica?
    a-)Bidu
    b-)Floquinho
    c-)Mingau
    d-)Monicão
    ```
    Responda com a alternativa que julgar correta.  
    Em seguida, será apresentada a segunda questão:
    ```bash
    Questão 2 - Qual a raça do Scooby-Doo?
    a-)Labrador
    b-)Dogue Alemão
    c-)Doberman
    d-)Pastor Alemão
    ```
    Responda com a alternativa que julgar correta. 
    Por fim, serão apresentados a quantidade de acertos e erros e o resultado de cada questão:
    ```bash
    Você acertou 2 questões e errou 0 questões!
    Questão 1: Resposta correta! Monicão é o cachorro da Mônica.
    Questão 2: Resposta correta! Dogue Alemão é a raça do Scooby-Doo.
    ```

## :hammer_and_wrench: Tecnologias e Ferramentas Utilizadas
- Linguagem de Programação: **Python**
- IDE: **Visual Studio Code**

## :busts_in_silhouette: Desenvolvedora
[Virgínia Letícia Afonso](https://github.com/VLAfonso)

## :scroll: Licença
Este projeto está licenciado sob a MIT License.