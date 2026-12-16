import socket
#TCP - клиент "эхо-клиент" отправляет на сервер все, что созд пользователь
HOST = "192.168.1.42"#адрес сервера
PORT = 65432 #порт сервера

#создаем потоковый сокет
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    
    client.connect((HOST, PORT))
    while True:
        message = input("Введите сообщение (или 'exit'): ")
        if message == "exit":
            break
        client.sendall(message.encode("utf-8"))
        answer = client.recv(1024)
        print("Эхо от сервера:", answer.decode("utf-8"))
