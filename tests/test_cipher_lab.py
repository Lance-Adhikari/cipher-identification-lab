from cipher_lab.identifier import identify
from cipher_lab.decoders import decode_base64, decode_hex, decode_binary, decode_rot13, decode_atbash


def test_identifies_base64():
    assert "base64" in identify("SGVsbG8=")


def test_identifies_hex():
    assert "hexadecimal" in identify("0x48656c6c6f")


def test_identifies_binary():
    assert "binary" in identify("01001000 01101001")


def test_decodes_base64():
    assert decode_base64("SGVsbG8=") == "Hello"


def test_decodes_hex():
    assert decode_hex("0x48656c6c6f") == "Hello"


def test_decodes_binary():
    assert decode_binary("01001000 01101001") == "Hi"


def test_decodes_rot13():
    assert decode_rot13("Uryyb") == "Hello"


def test_decodes_atbash():
    assert decode_atbash("Svool") == "Hello"