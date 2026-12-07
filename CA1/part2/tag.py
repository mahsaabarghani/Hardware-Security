import socket, hashlib, random, logging, os

logging.basicConfig(
    filename='tag.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

SERVER_ADDR = '127.0.0.1'
SERVER_PORT = 50000
PSK = os.environ["CA1_PSK"]

def make_nonce():
    return random.randint(1_000_000, 9_999_999)

def hash512(data):
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha512(data).hexdigest()

def xor_hex(a, b):
    return format(int(a, 16) ^ int(b, 16), 'x')

def authenticate():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((SERVER_ADDR, SERVER_PORT))

    data = sock.recv(2048).decode().split(',')
    m1, h1 = data[0], data[1]
    hpsk = hash512(PSK)
    n1 = int(xor_hex(hpsk, m1), 16)

    if h1 == hash512(str(n1) + PSK):
        n2 = make_nonce()
        m2 = xor_hex(hpsk, format(n2, 'x'))
        h2 = hash512(str(n1) + str(n2) + PSK + PSK)
        sock.sendall(f"{m2},{h2}".encode())

        reply = sock.recv(2048).decode()
        if reply != "FAIL" and reply == hash512(str(n2) + PSK):
            logging.info("Mutual auth succeeded")
        else:
            logging.warning("Mutual auth failed")
    else:
        logging.warning("Challenge check failed")

    sock.close()

if __name__ == "__main__":
    if not os.path.exists('tag.log'):
        open('tag.log','w').close()
    authenticate()
