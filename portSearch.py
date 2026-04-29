import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor

def scan_port(ip, port):
    """Функция для проверки одного IP-адреса."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1.5)  # Немного увеличим таймаут для стабильности
    try:
        result = sock.connect_ex((str(ip), port))
        if result == 0:
            return f"[+] {ip}:{port} - ОТКРЫТ"
    except Exception:
        pass
    finally:
        sock.close()
    return None

def main():
    target_input = input("Введите IP или диапазон (например, 192.168.1.1 или 192.168.1.0/24): ")
    port_input = input("Введите порт для сканирования: ")

    try:
        port = int(port_input)
        network = ipaddress.ip_network(target_input, strict=False)
        
        print(f"\nСканирую сеть... (использую до 100 потоков)")
        
        # ThreadPoolExecutor запускает функции параллельно
        # max_workers=100 означает, что одновременно проверяются 100 IP
        with ThreadPoolExecutor(max_workers=100) as executor:
            # Запускаем задачи
            futures = [executor.submit(scan_port, ip, port) for ip in network]
            
            # Выводим результаты по мере готовности
            found_any = False
            for future in futures:
                res = future.result()
                if res:
                    print(res)
                    found_any = True
        
        if not found_any:
            print("Открытых портов не обнаружено.")

    except ValueError:
        print("Ошибка: Неверный формат IP или порта.")
    except KeyboardInterrupt:
        print("\nСканирование остановлено.")

if __name__ == "__main__":
    main()
