def reverse_words(input):
    for i in range(len(input) // 2):
        j = len(input)
        temp = input[i]
        input[i] = input[j - i - 1]
        input[j - i - 1] = temp

    return " ".join(input)

def main():
    input_text = input("Enter your input: ").split(" ")
    print(input_text)
    reversed_string = reverse_words(input_text)

    print(f"Given string after reversing each words: {reversed_string}")
    return

if __name__ == "__main__":
    main()