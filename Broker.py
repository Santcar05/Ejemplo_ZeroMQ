import zmq

def main():
    context = zmq.Context()

    # Socket para recibir mensajes de publicadores
    frontend = context.socket(zmq.XSUB)
    frontend.bind("tcp://*:5559")

    # Socket para enviar mensajes a suscriptores
    backend = context.socket(zmq.XPUB)
    backend.bind("tcp://*:5560")

    # Enrutador de mensajes
    zmq.proxy(frontend, backend)

if __name__ == "__main__":
    print("Broker corriendo en puertos 5559 (PUB) y 5560 (SUB)...")
    main()
