import base64
import codecs
import string


MORSE = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E",
    "..-.": "F", "--.": "G", "....": "H", "..": "I", ".---": "J",
    "-.-": "K", ".-..": "L", "--": "M", "-.": "N", "---": "O",
    ".--.": "P", "--.-": "Q", ".-.": "R", "...": "S", "-": "T",
    "..-": "U", "...-": "V", ".--": "W", "-..-": "X", "-.--": "Y",
    "--..": "Z"
}


def decode_hex(text: str) -> str:
    clean = "".join(text.strip().split())

    if clean.lower().startswith("0x"):
        clean = clean[2:]

    return bytes.fromhex(clean).decode("utf-8", errors="replace")


def decode_binary(text: str) -> str:
    clean = "".join(text.strip().split())
    chunks = [clean[i:i + 8] for i in range(0, len(clean), 8)]

    return "".join(chr(int(chunk, 2)) for chunk in chunks)


def decode_base64(text: str) -> str:
    clean = "".join(text.strip().split())

    return base64.b64decode(clean).decode("utf-8", errors="replace")


def decode_rot13(text: str) -> str:
    return codecs.decode(text, "rot_13")


def decode_atbash(text: str) -> str:
    alphabet = string.ascii_lowercase
    reversed_alphabet = alphabet[::-1]

    result = ""

    for char in text:
        if char.islower():
            result += reversed_alphabet[alphabet.index(char)]
        elif char.isupper():
            result += reversed_alphabet[alphabet.index(char.lower())].upper()
        else:
            result += char

    return result


def decode_morse(text: str) -> str:
    words = text.strip().split(" / ")
    decoded_words = []

    for word in words:
        letters = word.split()
        decoded_words.append("".join(MORSE.get(letter, "?") for letter in letters))

    return " ".join(decoded_words)


def try_all_decoders(text: str) -> dict[str, str]:
    """
    Try multiple safe beginner decoders.
    Errors are caught so the program does not crash.
    """
    results = {}

    decoders = {
        "hex": decode_hex,
        "binary": decode_binary,
        "base64": decode_base64,
        "rot13": decode_rot13,
        "atbash": decode_atbash,
        "morse": decode_morse,
    }

    for name, function in decoders.items():
        try:
            results[name] = function(text)
        except Exception:
            results[name] = "Not valid for this decoder"

    return results