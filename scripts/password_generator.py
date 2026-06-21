"""Secure password generator with customizable options."""
import secrets
import string


def generate_password(length: int = 16, use_symbols: bool = True) -> str:
    chars = string.ascii_letters + string.digits
    if use_symbols:
        chars += string.punctuation
    return ''.join(secrets.choice(chars) for _ in range(length))


def generate_passphrase(word_count: int = 4) -> str:
    wordlist = [
        'apple', 'bridge', 'castle', 'dragon', 'eagle', 'forest',
        'guitar', 'harbor', 'island', 'jungle', 'kindle', 'lantern',
        'mountain', 'noble', 'ocean', 'planet', 'quantum', 'river',
        'sunset', 'thunder', 'umbrella', 'valley', 'winter', 'zenith',
    ]
    words = [secrets.choice(wordlist) for _ in range(word_count)]
    return '-'.join(words) + f'-{secrets.randbelow(9999):04d}'


if __name__ == '__main__':
    print("=== Password Generator ===\n")
    print(f"Strong Password (16 chars):  {generate_password(16)}")
    print(f"Long Password   (24 chars):  {generate_password(24)}")
    print(f"No Symbols      (12 chars):  {generate_password(12, use_symbols=False)}")
    print(f"Passphrase:                  {generate_passphrase()}")
