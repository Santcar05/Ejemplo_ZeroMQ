import zmq

def main():
    context = zmq.Context()
    subscriber = context.socket(zmq.SUB)

    # Cambia la IP por la del broker en tu red
    subscriber.connect("tcp://127.0.0.1:5560")

    # Nos suscribimos al tópico "TOPIC1"
    subscriber.setsockopt_string(zmq.SUBSCRIBE, "TOPIC1")

    while True:
        msg = subscriber.recv_string()
        print(f"Recibido: {msg}")

if __name__ == "__main__":
    main()
