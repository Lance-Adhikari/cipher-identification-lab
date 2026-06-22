# Learning Notes — Cryptography Day 01

## 1. Encoding vs Encryption vs Cipher

Encoding changes data into another format so computers or systems can read it.
Examples:
- Base64
- Hexadecimal
- Binary
- Morse code

Encryption hides data using a key or algorithm.
Examples:
- AES
- RSA
- Vigenère cipher

A cipher is a method used to encrypt or transform a message.

## 2. How to Identify Common Patterns

| Pattern | Likely Type | Example |
|---|---|---|
| Starts with `0x` | Hexadecimal | `0x48656c6c6f` |
| Ends with `=` | Base64 | `SGVsbG8=` |
| Only uses 0 and 1 | Binary | `01001000 01101001` |
| Uses 0-9 and A-F | Hexadecimal | `48656c6c6f` |
| Uses dots, dashes, and slashes | Morse Code | `.... . .-.. .-.. ---` |
| Looks like normal letters but unreadable | Substitution cipher | ROT13, Atbash, Caesar |
| Same letters but odd order | Transposition cipher | Rail Fence |

## 3. Classical Cipher Categories

### Substitution Ciphers

Substitution ciphers replace letters with other letters.

Examples:
- ROT13
- Caesar cipher
- Atbash
- Affine cipher

### Polyalphabetic Ciphers

Polyalphabetic ciphers use multiple substitution alphabets.

Example:
- Vigenère cipher

### Transposition Ciphers

Transposition ciphers do not replace letters. They rearrange the position of letters.

Example:
- Rail Fence cipher

## 4. CyberChef Workflow

CyberChef uses a recipe-based approach:

1. Put suspicious text into the input box.
2. Guess the format based on patterns.
3. Add operations like From Base64, From Hex, ROT13, etc.
4. Check if the output becomes readable.
5. If not readable, try another operation or chain multiple operations.

## 5. What I Built

I built a Python program that:
- Takes an input string
- Guesses the possible encoding/cipher type
- Tries simple decoders
- Prints readable results