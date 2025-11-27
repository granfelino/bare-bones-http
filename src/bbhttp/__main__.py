"""
Entry point to the bare-bones HTTP server. Listens on localhost:8080, handles
two paths of a GET method: "/hello" and "/time", where the first one returns
a hello message and the second one current date and time. Any other requests
will return a 404 error code.
"""

import socket
import logging
from bbhttp import response as rp
from bbhttp import parse

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s | %(levelname)s | %(module)s | %(message)s"
)

HOST = "localhost"
PORT = 8080


def conn_loop(conn: socket.socket) -> None:
    """
    A function handling receiving and returning data from and to the accepted
    connection which is passed into here. Returns nothing.

    Parameters
    ----------
    conn : socket.socket
        A socket of the counterpart accepted connection.
    """
    
    while True:
        data = conn.recv(1024)  # read up to 1024 bytes from the stream
        logging.debug(f"Data received: {data!r}")
        if not data:
            break  # if there is no data - quit
        method, path, ver, headers, body = parse.parse_incoming(data)
        response = rp.match_response(method, path, ver)
        conn.sendall(response)


def accept_loop(s: socket.socket) -> None:
    """
    A function containing the main loop of the server which blocks on the
    accept call. When a connection appears the function passes the control
    to the conn_loop. Returns nothing.

    Parameters
    ----------
    s : socket.socket
        Socket of the server which is already configured for accepting
        connections.
    """

    while True:
        logging.info("Waiting for a connection...")
        conn, addr = (
            s.accept()
        )  # blocks & waits, then accepts a connection -> gives me a counterpart socket and its address
        with conn:
            logging.info(f"A new connection: {addr}")
            conn_loop(conn)


def server_runner() -> None:
    """
    Main function of the server runner. Creates a AF_INET/SOCK_STREAM socket,
    sets a SO_REUSEADDR option on it, binds it to localhost:8080 and listens,
    limiting the OS incoming connections' queue to 1. Passes the control to
    the accept_loop. Returns nothing and accepts no parameters.

    AF_INET/SOCK_STREAM configuration ensures we use the Internet domain and
    a stream socket, which translates to TCP.

    The SO_REUSEADDR was added here for easier debugging and test runs, so as
    not to wait 2 minutes each time the server crashed.
    """

    # create a socket which operates on ipv4 and streams -> implied TCP
    with socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM) as s:
        s.setsockopt(
            socket.SOL_SOCKET, socket.SO_REUSEADDR, 1
        )  # set socket option so that the address could be reused even when TCP is waiting for connection
        s.bind(
            (HOST, PORT)
        )  # anything on this host and this port should go to this socket
        s.listen(
            1
        )  # listen on the socket & only 1 connection will be waiting in the OS queue
        accept_loop(s)


def main():
    server_runner()


if __name__ == "__main__":
    main()
