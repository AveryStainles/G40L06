from random import shuffle
from string import ascii_uppercase

mixed_ascii = list(ascii_uppercase)
shuffle(mixed_ascii)

def encode_func(text: str) -> str:
    encoded_letters = [mixed_ascii[list(ascii_uppercase).index(letter.upper())] if letter.upper() in ascii_uppercase else letter for letter in list(text)]
    return "".join(encoded_letters).strip()


def decode_func(text: str):
    decoded_letters = [ascii_uppercase[mixed_ascii.index(letter.upper())] if letter.upper() in mixed_ascii else letter for letter in list(text)]
    return "".join(decoded_letters).strip().capitalize()


def run_functions(sentence: str):
    encoded_text = encode_func(sentence)
    decoded_text = decode_func(encoded_text)
    print(encoded_text)
    print(decoded_text + "\n")


# Test the methods
sentence1 = "The quick brown fox jumped over the lazy dog"
sentence2 = "teeter totter"
sentence3 = "Luke, I am your father"
sentence4 = "I love it when a plan comes together"
sentence5 = "I\'m Larry, this is my brother Darryl and my other brother Darryl."

run_functions(sentence1)
run_functions(sentence2)
run_functions(sentence3)
run_functions(sentence5)
run_functions(sentence5)
