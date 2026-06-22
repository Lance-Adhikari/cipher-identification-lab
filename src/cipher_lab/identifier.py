import re

BASE64_RE = re.compile(r"^[A-Za-z0-9+/]+={0,2}$")
HEX_RE = re.compile(r"^(0x)?[0-9a-fA-F]+$")
BINARY_RE = re.compile(r"^[01\s]+$")
MORSE_RE = re.compile(r"^[.\-/\s]+$")


def identify(text: str) -> list[str]:
    """
    Identify possible encoding or cipher types based on visible patterns.
    """
    original = text.strip()
    compact = "".join(original.split())

    findings = []

    if compact.lower().startswith("0x") and HEX_RE.fullmatch(compact):
        findings.append("hexadecimal")

    elif len(compact) % 2 == 0 and HEX_RE.fullmatch(compact) and any(c.isalpha() for c in compact):
        findings.append("hexadecimal")

    if BINARY_RE.fullmatch(original) and set(compact) <= {"0", "1"} and len(compact) % 8 == 0:
        findings.append("binary")

    if len(compact) % 4 == 0 and BASE64_RE.fullmatch(compact) and any(c in compact for c in "=+/"):
        findings.append("base64")

    if MORSE_RE.fullmatch(original) and "." in original and "-" in original:
        findings.append("morse code")

    if original.isalpha() and not findings:
        findings.append("possible substitution cipher")

    return findings or ["unknown"]