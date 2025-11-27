## Goal:
Understand the raw structure of an HTTP request/response and how a server listens, accepts connections, parses input, and sends output.

## Implemented:

### A server that:

* Accepts a TCP connection using socket
* Reads raw HTTP text
* Parses:
    * request line
    * method (GET, POST)
    * path
    * headers
* Sends a manual HTTP response (HTTP/1.1 200 OK …)

### Support for:
* GET /hello → returns "Hello from raw server"
* GET /time → returns current timestamp
* If path not found → return 404 Not Found
