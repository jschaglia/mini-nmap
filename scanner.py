import socket
import threading
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

open_ports = []
lock = threading.Lock()

def scan_port(host: str, port: int, timeout: float, semaphore: threading.Semaphore):
    with semaphore:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            if result == 0:
                try:
                    service = socket.getservbyport(port)
                except OSError:
                    service = "unknown"
                banner = grab_banner(sock)
                with lock:
                    open_ports.append((port, service, banner))
                    print(f"{Fore.GREEN}[OPEN]{Style.RESET_ALL} "
                          f"Port {port:5d}/tcp  {service:<15}  {banner}")
            sock.close()
        except socket.error:
            pass

def grab_banner(sock: socket.socket) -> str:
    try:
        sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
        return sock.recv(1024).decode(errors="ignore").split("\n")[0].strip()
    except Exception:
        return ""

def scan(host: str, ports: range, timeout=1.0, max_threads=100):
    print(f"\n{Fore.CYAN}Scanning {host} — {len(ports)} ports{Style.RESET_ALL}")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    semaphore = threading.Semaphore(max_threads)
    threads = []
    for port in ports:
        t = threading.Thread(target=scan_port,
                             args=(host, port, timeout, semaphore))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return sorted(open_ports)