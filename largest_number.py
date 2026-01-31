def largest(input_list):
    largest = 0
    for i in range(len(input_list)):
        if largest < input_list[i]:
            largest = input_list[i]
    
    return largest

def main():
    n = int(input("Enter list index: "))
    print("Enter your number: ")
    input_list = [int(input()) for _ in range(n)]
    
    largest_number = largest(input_list)
    print(f"Largest number: {largest_number}")

if __name__ == "__main__":
    main()