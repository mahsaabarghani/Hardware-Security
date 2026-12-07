import socket, hashlib, random, logging, os

logging.basicConfig(
    filename='reader.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

BIND_ADDR = '127.0.0.1'
BIND_PORT = 50000
PSK = os.environ["CA1_PSK"]

def generate_nonce():
    return random.randint(1_000_000, 9_999_999)

def hash512(data):
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha512(data).hexdigest()

def xor_hex(a, b):
    return format(int(a, 16) ^ int(b, 16), 'x')

def run_reader():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((BIND_ADDR, BIND_PORT))
    sock.listen(1)
    logging.info("Reader up on %s:%s", BIND_ADDR, BIND_PORT)

    while True:
        conn, _ = sock.accept()
        try:
            n1 = generate_nonce()
            hpsk = hash512(PSK)
            m1 = xor_hex(hpsk, format(n1, 'x'))
            h1 = hash512(str(n1) + PSK)
            conn.sendall(f"{m1},{h1}".encode())

            resp = conn.recv(2048).decode().split(',')
            m2, h2 = resp[0], resp[1]
            n2 = int(xor_hex(hpsk, m2), 16)

            h2_check = hash512(str(n1) + str(n2) + PSK + PSK)
            if h2 == h2_check:
                h3 = hash512(str(n2) + PSK)
                conn.sendall(h3.encode())
                logging.info("Session successful")
            else:
                conn.sendall(b"FAIL")
                logging.warning("Authentication failed")
        except Exception as e:
            logging.error("Error: %s", e)
            conn.sendall(b"FAIL")
        finally:
            conn.close()

if __name__ == "__main__":
    if not os.path.exists('reader.log'):
        open('reader.log','w').close()
    run_reader()
