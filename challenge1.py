import re

def decoded_message(encoded: str)->str:
    without_digits="".join(ch for ch in encoded if not ch.isdigit())
    raw_words=[token for token in re.split(r"[^A-Za-z]+",without_digits)if token]
    decoded_words=[word[::-1].capitalize() for word in raw_words]

    if not decoded_words:
        return "No valid message found"

    return " ".join(decoded_words).strip()

if __name__=="__main__":
    encoded_input=input("Enter encoded message:")
    print("Decoded message:",decoded_message(encoded_input))
