import socket as sck

def get_port():
  s = sck.socket(sck.AF_INET, sck.SOCK_STREAM)
  s.bind(("127.0.0.1", 0))
  port = s.getsockname()[1]
  s.close()
  return port

port = get_port()
