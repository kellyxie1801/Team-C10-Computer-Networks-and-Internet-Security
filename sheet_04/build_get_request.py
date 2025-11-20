from urllib.parse import urlparse

def  build_get_request(url: str) -> bytes:
    
    o = urlparse(url)
    request = 'GET ' + o.path + ' HTTP/1.1\r\nConnection: close\r\nHost: ' + o.netloc + '\r\n\r\n'

    return request.encode("utf8")
