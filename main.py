while True:
        try:
            
            num = int(input("\nEnter a number (or type 'q' to quit): "))
          

            if num % 2 == 0:
                if num%4==0:
                 print(f"The number {num} is even and multiple of 4.")
                else:
                 print(f"The number {num} is even.")
            else:
                print(f"The number {num} is odd.")

            
            check_input =int(input("Enter another number to divide by: "))
            

            if check_input== 0:
                print("You cannot divide by zero.")
            elif num % check_input == 0:
                print(f"{num} divides evenly by {check_input}.")
            else:
                print(f"{num} does not divide evenly by {check_input}.")

        except ValueError:
            print("Invalid input. Please enter a valid number or 'q' to quit.")