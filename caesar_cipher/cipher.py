
import string

_ascii_lowercase = string.ascii_lowercase
_SHIFT = 3

def encode(message: str) -> str:
    result = ""
    for ch in message:
        if ch in _ascii_lowercase:
            index = _ascii_lowercase.index(ch)
            new_index = (index + _SHIFT) % 26
            result += _ascii_lowercase[new_index]
        else:
            result += ch
    return result
    
       
def decode(message: str) -> str:
    result = ""
    for ch in message:
        if ch in _ascii_lowercase:
            index = _ascii_lowercase.index(ch)
            result +=_ascii_lowercase[(index - _SHIFT) % 26]
        else:
            result += ch
    return result

if __name__ == "__main__":
    print(encode("test"))
    print(decode("whvw"))


