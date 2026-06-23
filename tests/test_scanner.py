import socket

from main import resolve_host
import pytest
from unittest.mock import patch, MagicMock
from scanner import scan_port, grab_banner
import threading

def test_open_port_detected():
    semaphore = threading.Semaphore(1)
    with patch("socket.socket") as mock_sock:
        instance = mock_sock.return_value
        instance.connect_ex.return_value = 0
        instance.recv.return_value = b"SSH-2.0-OpenSSH_8.9"
        scan_port("127.0.0.1", 22, 1.0, semaphore)
    # Si no lanza excepción, el test pasa

def test_closed_port_ignored():
    semaphore = threading.Semaphore(1)
    with patch("socket.socket") as mock_sock:
        instance = mock_sock.return_value
        instance.connect_ex.return_value = 111  # ECONNREFUSED
        scan_port("127.0.0.1", 9999, 1.0, semaphore)

def test_invalid_host_raises():
    with patch("socket.gethostbyname", side_effect=socket.gaierror("Name not resolved")):
        with pytest.raises(SystemExit):
            resolve_host("this.host.does.not.exist.xyz")