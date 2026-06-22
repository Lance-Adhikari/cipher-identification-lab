## What I Learned

This project helped me understand that identifying ciphers often starts with pattern recognition.

For example:
- Text ending in `=` may be Base64.
- Text starting with `0x` is likely hexadecimal.
- Text containing only `0` and `1` may be binary.
- Dots and dashes may represent Morse code.
- If the letters look scrambled but still alphabetic, it may be a substitution cipher.
- If the same letters are present but in a strange order, it may be a transposition cipher.

I also learned how CyberChef-style recipes can be converted into Python scripts.
Instead of dragging operations manually, I wrote Python functions that identify and decode common formats.

## Future Improvements

- Add Caesar cipher brute force
- Add Vigenère cipher with a known key
- Add Rail Fence cipher decoder
- Add a simple web interface using Flask
- Add screenshots and example walkthroughs