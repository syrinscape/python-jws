import base64
import json

def base64url_decode(input):
    if not isinstance(input, bytes):
        input = input.encode('UTF-8')
    input += b'=' * (4 - (len(input) % 4))
    return base64.urlsafe_b64decode(input)
def base64url_encode(input):
    if not isinstance(input, bytes):
        input = input.encode('UTF-8')
    encoded = base64.urlsafe_b64encode(input).replace(b'=', b'')
    return str(encoded.decode('ASCII'))

def to_json(a): return json.dumps(a)
def from_json(a): return json.loads(a)
def to_base64(a): return base64url_encode(a)
def from_base64(a): return base64url_decode(a)
def encode(a): return to_base64(to_json(a))
def decode(a): return from_json(from_base64(a))
