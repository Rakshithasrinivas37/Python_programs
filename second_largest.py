def second_largest(input):
    largest = input[0]
    second_largest = 0
    for num in input:
        if (num > largest):
            second_largest = largest
            largest = num
        elif largest > num > second_largest:
            second_largest = num

    return second_largest 

def main():
    n = int(input("Enter list index: "))
    print("Enter your number: ")
    input_list = [int(input()) for _ in range(n)]

    if len(input_list) < 2:
        print("List size should be atleast 2")
        return
    
    second_largest_num = second_largest(input_list)
    print(f"Second largest number: {second_largest_num}")

if __name__ == "__main__":
    main()