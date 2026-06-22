import argparse

from cipher_lab.identifier import identify
from cipher_lab.decoders import try_all_decoders


def main():
    parser = argparse.ArgumentParser(description="Cipher Identification & Decoder Lab")
    parser.add_argument("text", help="Text to identify and decode")

    args = parser.parse_args()

    print("\n=== Cipher Identification Lab ===")
    print(f"Input: {args.text}")

    guesses = identify(args.text)

    print("\nPossible type(s):")
    for guess in guesses:
        print(f"- {guess}")

    print("\nDecoder attempts:")
    results = try_all_decoders(args.text)

    for decoder, output in results.items():
        print(f"{decoder}: {output}")


if __name__ == "__main__":
    main()