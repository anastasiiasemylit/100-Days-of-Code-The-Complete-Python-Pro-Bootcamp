alfabet = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]

def caesar(original_text, shift_amount, direct):
    if direct == 'decode':
        shift_amount *= -1
    coded_text = []
    for t in original_text:
        t_lower = t.lower()
        if t_lower not in alfabet:
            coded_text.append(t)
            continue
        index = alfabet.index(t_lower)
        while index + shift_amount >= len(alfabet):
            index -= len(alfabet)
        if t_lower == t:
            coded_text.append(alfabet[index + shift_amount])
        else:
            coded_text.append(alfabet[index + shift_amount].upper())

    print(f"Here's the {direct}d result: {''.join(coded_text)}")

should_continue = True
while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n")
    shift = int(input("Type the shift number:\n"))
    caesar(text, shift, direction)
    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower()
    if restart == 'no':
        should_continue = False
        print("Goodbye!")