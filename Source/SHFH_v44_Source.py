from random import randint, choice
from hashlib import sha512


class Operations:
    def __init__(self, myinput, intensity, passkey, clean):
        self.clean = clean
        self.myinput: str = myinput
        self.fluff_amount: int = intensity
        self.data_dict = {
            # Dictionary
        }
        self.reversed_data_dict = {v: k for k, v in self.data_dict.items()}

    def encrypt(self):
        # Encryption Work
        return "Data"

    def decrypt(self):
        # Decryption Work
        return "Data"


def controller(do_what: str, intensity: int or str, passkey: str, clean: bool, myinput: str) -> str:
    """
    The main controller for this program, use this controller for better results while using this program

    :param do_what: What do you want to do? encrypt('encode') or decrypt('decode')

    :param intensity: How strong should the encryption be? Chose a number from 1-500000

    :param passkey: Enter a password to encode/decode

    :param clean: Do you want to clean (takes time but does not immediately exit execution once done encoding/decoding, takes only (True or False)

    :param myinput: Enter what needs to be encoded/decoded

    :returns: A string, which depending on the condition changes.
    """
    max_intensity_value = 500000
    try:
        if intensity < 1 or intensity > max_intensity_value:
            return f"Invalid intensity, please pick a intensity from 1-{max_intensity_value}"
        elif not str(intensity).isdigit():
            return f"Please enter a digit from 1-{max_intensity_value}"
    except Exception:
        return f"Invalid Syntax entered for [parameter] intensity :: your input :- {intensity}"

    if do_what.lower() == 'encode':
        return Operations(myinput=myinput, intensity=intensity, passkey=passkey, clean=clean).encrypt()
    elif do_what.lower() == 'decode':
        return Operations(myinput=myinput, intensity=intensity, passkey=passkey, clean=clean).decrypt()
    else:
        return "Invalid Input for [var] myinput"
