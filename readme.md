# Caesar Cipher 🥷

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
[![GitHub](https://img.shields.io/badge/GitHub-ananas1kexe-black?logo=github)](https://github.com/ananas1kexe)

A simple Python library for the **Caesar Cipher**.  
Allows you to **encode and decode** messages with a customizable shift (default +3).

---

## 🚀 Installation

### From GitHub (recommended)

```bash
git clone https://github.com/ananas1kexe/caesar-cipher.git
cd caesar-cipher
pip install .
```
--- 

## Usage

```
from caesar_cipher import encode, decode

# Encode a message
encoded = encode("hello world")
print(encoded)  # output: khoor zruog

# Decode a message
decoded = decode(encoded)
print(decoded)  # output: hello world
```

## License

[MIT License](https://github.com/Ananas1kexe/caesar-cipher/blob/main/LICENSE)