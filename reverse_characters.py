def reverse(input): ## Reverse in one line statement -> input[::-1]
    input_list = list(input)
    for i in range(len(input) // 2):
        j = len(input)
        temp = input_list[i]
        input_list[i] = input_list[j - i - 1]
        input_list[j - i - 1] = temp
    return ''.join(input_list)

def main():
    input_text = input("Enter your string: ")
    reversed_string = reverse(input_text)

    print(f"Reversed string is {reversed_string}")
    return

if __name__ == "__main__":
    main()