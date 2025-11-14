import string

#Set up the dictionary for the shift. Here we import the ascii library both uppercase and lowercase letters. We then put them in a dictionary to use later.
def shift_translator(shift)-> dict:
    lowercase: str = string.ascii_lowercase
    uppercase: str = string.ascii_uppercase

    shift %= 26

    shift_lowercase: str = lowercase[shift:] + lowercase[:shift]
    shift_uppercase: str = uppercase[shift:] + uppercase[:shift]

    translator: dict = str.maketrans(lowercase + uppercase, shift_lowercase + shift_uppercase)
    return translator

#Here we are putting the translator dictionary again the message and shifting the bottom half of the table to get the new encrypted string.
def shift(message: str, shift_amount: int)-> str:
    table = shift_translator(shift_amount)
    return message.translate(table)


#Here we ask the user for an input 1-25 (26 is just the same value) and a mesage to encode. It then calls the shift function and then returns the encoded and decoded output.
def main():
    while True:
        try:
            raw_shift = input("Enter shift (1-25) here: ").strip()
            shift_val = int(raw_shift)
            if not 1 <= shift_val <=25:
                raise ValueError
            break
        except ValueError:
            print("A number between 1 and 25 please.")


    user_input: str = input("Your message: ")

    encrypted_message: str = shift(user_input, shift_val)
    print(f"Encrypted: {encrypted_message}")

    decrypted_message: str = shift(encrypted_message, -shift_val)
    print(f"Decrypted: {decrypted_message}")

if __name__ == "__main__":
    main()