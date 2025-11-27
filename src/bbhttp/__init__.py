"""
This package contains a simple HTTP server made from scratch, for learning
purposes. Listens on localhost:8080, handles two paths of a GET method: 
"/hello" and "/time", where the first one returns a hello message and the 
second one current date and time. Any other requests will return a 404 error
code.

Usage:
`python -m bbhttp`
`http://localhost:8080/hello`
`http://localhost:8080/time`
"""

# __init__.py
# empty
