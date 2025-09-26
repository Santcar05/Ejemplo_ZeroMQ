import zmq
import time

def main():
    context = zmq.Context()
    publisher = context.socket(zmq.PUB)

    # Cambia la IP por la del broker en tu red
    publisher.connect("tcp://127.0.0.1:5559")

    i = 0
    while True:
        msg = f"TOPIC1 Hola {i}"
        publisher.send_string(msg)
        print(f"Publicado: {msg}")
        time.sleep(1)
        i += 1

if __name__ == "__main__":
    main()
