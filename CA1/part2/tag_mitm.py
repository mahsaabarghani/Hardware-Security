import socket, hashlib, random, logging, os

logging.basicConfig(
    filename='tag_mitm.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

PROXY_ADDR = '127.0.0.1'
PROXY_PORT = 65433
PSK = os.environ["CA1_PSK"]

def make_nonce():
    return random.randint(1_000_000, 9_999_999)

def hash512(data):
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha512(data).hexdigest()

def xor_hex(a, b):
    return format(int(a, 16) ^ int(b, 16), 'x')

def connect_through_mitm():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((PROXY_ADDR, PROXY_PORT))

    m1, h1 = sock.recv(2048).decode().split(',')
    hpsk = hash512(PSK)
    n1 = int(xor_hex(hpsk, m1), 16)
    if h1 != hash512(str(n1) + PSK):
        logging.warning("Possible MITM detected")
        sock.close()
        return

    n2 = make_nonce()
    m2 = xor_hex(hpsk, format(n2, 'x'))
    h2 = hash512(str(n1) + str(n2) + PSK + PSK)
    sock.sendall(f"{m2},{h2}".encode())

    resp = sock.recv(2048).decode()
    if resp == hash512(str(n2) + PSK):
        logging.info("Authenticated via MITM proxy")
    else:
        logging.warning("Authentication failed")

    sock.close()

if __name__ == "__main__":
    if not os.path.exists('tag_mitm.log'):
        open('tag_mitm.log','w').close()
    connect_through_mitm()
