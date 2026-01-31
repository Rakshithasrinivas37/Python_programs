def check_palindrome(input):
    reversed_string = ''

    updated_input = ''

    ## To remove spaces
    for char in input:
        if char == " " :
            continue
        else:
            updated_input = updated_input + char 

    ## To get reversed string
    for i in range(len(updated_input)):
        j = len(updated_input)
        reversed_string = reversed_string + updated_input[j - i - 1]

    if reversed_string == updated_input:
        return 1
    else:
        return 0

def main():
    input_text = input("Enter your input: ").lower()

    if input_text == "":
        print("Please enter valid string")
        return
    
    result = check_palindrome(input_text)

    if result == 1:
        print("Given input is palindrome")
    else:
        print("Given input is not palindrome")

if __name__ == "__main__":
    main()