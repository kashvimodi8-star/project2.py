print("Welcome to the Pattern Generator and Number Analyzer!")

while True:
    print()
    print("Select an option:")
    print("1. Generate a Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")

    choice = input("Enter your choice: ")

  
    if choice == "1":
        rows = int(input("Enter the number of rows for the pattern: "))
        print()
        print("Pattern:")
        for i in range(1, rows + 1):
         print("$" * i)
            
    elif choice == "2":
        print()
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))

        if end <= start:
            print("End must be greater than start.")
        else:
            total = 0
            for num in range(start, end + 1):
                total = total + num
                if num % 2 == 0:
                    print("Number", num, "is Even")
                else:
                    print("Number", num, "is Odd")
            print("Sum of all numbers from", start, "to", end, "is:", total)

  
    elif choice == "3":
        print("Exiting the program. Goodbye!")
        break

 

   


