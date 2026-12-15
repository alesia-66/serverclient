# 1. Создаём сокет
import socket

HOST = "0.0.0.0"   # локальный адрес — только этот компьютер
PORT = 65432         # порт, на котором сервер "слушает"

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(3)  # максимум 3 секунды на подключение

# 1. Создаём потоковый сокет
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    # 2. Привязываем сокет к адресу и порту
    server.bind((HOST, PORT))
    # 3. Включаем режим прослушивания
    server.listen(1)
    print(f"Сервер запущен на {HOST}:{PORT}, жду подключение...")

    # 4. Принимаем подключение клиента
    conn, addr = server.accept()
    with conn:
        print(f"Клиент подключился: {addr}")
        # 5. Цикл чтения и отправки данных
        while True:
            data = conn.recv(1024)      # получаем данные от клиента
            if not data:                # клиент отключился
                print("Клиент отключился")
                break
            print(f"Получено: {data.decode('utf-8')}")
            conn.sendall(data)          # отправляем те же данные обратно
print("Сервер остановлен")