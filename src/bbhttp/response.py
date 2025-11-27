"""
Module containing functions responsible for creating and matching responses
the HTTP server handles.
"""

import logging
import datetime as dt
import sys

logger = logging.getLogger(__name__)
VERSION = "HTTP/1.1"
METHOD = "GET"


def __response(
    code: int, msg: str, header_names: list[str], header_vals: list[str], body: str
) -> bytes:
    """
    A private function which composes the response byte-string out of given
    values.

    Parameters
    ----------
    code : int
        The response's status code (200, 404, etc.)
    msg : str
        The response's status message (OK, Not Found, etc.)
    header_names : list[str]
        Header names of the response. Must be in the same order as header_vals.
    header_vals : list[str]
        Header values of the response. Must be in the same order as
        header_names.
    body : str
        Body of the response

    Returns
    -------
    bytes
        The byte-string representing the response constructed with the
        parameters.
    """

    request_line = " ".join([VERSION, str(code), msg])
    try:
        headers_zipped = zip(header_names, header_vals, strict=True)
        headers_str_list = [n + ": " + v for n, v in headers_zipped]
        headers = "\r\n".join(headers_str_list)
    except ValueError:
        logger.error("Header names and values length mismatch!")
        sys.exit(1)

    result = request_line + "\r\n" + headers
    result += "\r\n\r\n" + body
    result_bytes = result.encode(encoding="utf-8")
    logger.debug(f"Response created: {result}")
    return result_bytes


def response_hello() -> bytes:
    """
    Function responsible for returning a byte-string of a "hello from the
    server" response. Takes no parameters.

    Returns
    -------
    bytes
        A byte-string of the response.
    """

    code = 200
    msg = "OK"
    body = "hello from http server\n"
    h_names = ["Content-Type", "Content-Length"]
    h_vals = ["text/plain", str(len(body))]
    return __response(code, msg, h_names, h_vals, body)


def response_time() -> bytes:
    """
    Function responsible for returning a byte-string of a time response
    which returns the current time and date. Takes no parameters.

    Returns
    -------
    bytes
        A byte-string of the response.
    """

    code = 200
    msg = "OK"
    body = str(dt.datetime.now()) + "\n"
    h_names = ["Content-Type", "Content-Length"]
    h_vals = ["text/plain", str(len(body))]
    return __response(code, msg, h_names, h_vals, body)


def response_invalid() -> bytes:
    """
    Function responsible for returning a byte-string of a response signifying
    that an invalid request has been made (404). Takes no parameters.

    Returns
    -------
    bytes
        A byte-string of the response.
    """

    code = 404
    msg = "Page Not Found"
    body = "404 Not Found\n"
    h_names = ["Content-Type", "Content-Length"]
    h_vals = ["text/plain", str(len(body))]
    return __response(code, msg, h_names, h_vals, body)


RESP_DICT = {"/hello": response_hello, "/time": response_time}


def match_response(method: str, path: str, ver: str) -> bytes:
    """
    This function is responsible for matching the request line of the request
    received by the server to the correct function that creates the response
    byte-string.

    Parameters
    ----------
    method : str
        Method of the request the server received.
    path : str
        Path of the request the server received.
    ver : str
        Version of the protocol of the request the server received.

    Returns
    -------
    bytes
        The byte-string of appropriately matched response to the request.
    """

    if (ver != VERSION) or (method != METHOD):
        logging.info("Invalid request with version {ver} and method {method}")
        return response_invalid()

    return RESP_DICT.get(path, response_invalid)()
