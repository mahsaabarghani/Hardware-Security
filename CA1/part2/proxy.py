import socket, threading, hashlib, logging, os

logging.basicConfig(
    filename='proxy.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

READER_ADDR = '127.0.0.1'
READER_PORT = 65433 
PROXY_ADDR = '127.0.0.1'
PROXY_PORT = 65433 
PSK = os.environ["CA1_PSK"]

def hash512(data):
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha512(data).hexdigest()

def xor_hex(a, b):
    return format(int(a, 16) ^ int(b, 16), 'x')

class Proxy:
    def __init__(self):
        self.from_reader = None
        self.from_tag = None
        self.modified = False

    def start(self):
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((PROXY_ADDR, PROXY_PORT))
        srv.listen(1)
        self.from_tag, _ = srv.accept()
        self.from_reader = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.from_reader.connect((READER_ADDR, READER_PORT))

        t1 = threading.Thread(target=self.reader_to_tag)
        t2 = threading.Thread(target=self.tag_to_reader)
        t1.start(); t2.start()
        t1.join(); t2.join()

    def reader_to_tag(self):
        data = self.from_reader.recv(2048).decode().split(',')
        m1, h1 = data[0], data[1]
        m1_mod = xor_hex(m1, 'ff')
        self.from_tag.sendall(f"{m1_mod},{h1}".encode())
        self.modified = True
        while True:
            pkt = self.from_reader.recv(2048)
            if not pkt: break
            self.from_tag.sendall(pkt)

    def tag_to_reader(self):
        pkt = self.from_tag.recv(2048).decode().split(',')
        if self.modified:
            self.from_reader.sendall(",".join(pkt).encode())
        else:
            self.from_reader.sendall(",".join(pkt).encode())

if __name__ == "__main__":
    if not os.path.exists('proxy.log'):
        open('proxy.log','w').close()
    Proxy().start()
