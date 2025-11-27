"""
This module contains a function responsible for parsing incoming HTTP requests.
"""

import logging

logger = logging.getLogger(__name__)

# A type alias for a tuple containing all parts of an HTTP request (method,
# path, protocol version, headers and body.
ParsedHTML = tuple[str, str, str, dict[str, str], str]

def parse_incoming(data: bytes) -> ParsedHTML:
    """
    This function parses the incoming byte-string representing an HTTP request.

    Parameters
    ----------
    data : bytes
        The byte-string representing an HTTP request.

    Returns
    -------
    ParsedHTML
        A tuple representing each part of the parsed request (method, path,
        protocol version, headers and body).

    See Also
    --------
    ParsedHTML : type alias for a tuple representing an HTTP request's parts.
    """

    data_s = data.decode().split("\r\n")
    data_gen = (x for x in data_s)

    req_line = next(data_gen)
    method, path, version = req_line.split(" ")

    headers = {}
    current = next(data_gen)
    while current != "":
        header_g = (x for x in current.split(":"))
        name = next(header_g).strip()
        val = next(header_g).strip()
        headers[name] = val
        current = next(data_gen)

    body = next(data_gen)

    logger.debug("Parsed request:")
    logger.debug(f"Request line: {req_line}")
    logger.debug(f"Method: {method}\nPath: {path}\nVersion: {version}")
    logger.debug(f"Headers: {headers}")
    logger.debug(f"Body: {body}")
    return (method, path, version, headers, body)
