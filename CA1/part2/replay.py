import socket, hashlib, time, logging, os

logging.basicConfig(
    filename='replay.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

ADDR = '127.0.0.1'
PORT = 65432
PSK = os.environ["CA1_PSK"]

def hash512(data):
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha512(data).hexdigest()

def xor_hex(a, b):
    return format(int(a, 16) ^ int(b, 16), 'x')

def simulate():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s1:
        s1.connect((ADDR, PORT))
        m1, h1 = s1.recv(2048).decode().split(',')
        hpsk = hash512(PSK)
        n1 = int(xor_hex(hpsk, m1), 16)
        n2 = 87654321
        m2 = xor_hex(hpsk, format(n2, 'x'))
        h2 = hash512(str(n1) + str(n2) + PSK + PSK)
        s1.sendall(f"{m2},{h2}".encode())
        h3 = s1.recv(2048).decode()
    time.sleep(2)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s2:
        s2.connect((ADDR, PORT))
        new_m1, new_h1 = s2.recv(2048).decode().split(',')
        s2.sendall(f"{m2},{h2}".encode())
        result = s2.recv(2048).decode()
        if result == "FAIL":
            logging.info("Replay prevented")
        else:
            logging.warning("Replay succeeded")

if __name__ == "__main__":
    if not os.path.exists('replay.log'):
        open('replay.log','w').close()
    simulate()
