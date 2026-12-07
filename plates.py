def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if s[0:2].isalpha():
        if 2 <= len(s) <= 6:
            if s[-1].isdigit():
                if s.isalnum():
                    for i, char in enumerate(s):
                              if not s[:i].isalpha() and char == "0":
                                   return True

main()