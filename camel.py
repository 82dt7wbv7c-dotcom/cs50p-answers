def main():
    camel = input("camelCase: ")
    print(f"snake_case: {convert(camel)}")
    

def convert(camel):
    for letter in camel:
        if letter == letter.capitalize():
            letter_new = f"_{letter}"
            camel = camel.replace(letter, letter_new.lower())
    return camel
    

main()