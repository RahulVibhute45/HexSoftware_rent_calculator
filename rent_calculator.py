def calculate_total_rent():
    """Calculates total rent over a specified number of months."""
    

    try:
        # Get user input for rent and duration
        monthly_rent = float(input("Enter the monthly rent amount: "))
        number_of_months = int(input("Enter the number of months: "))
        
        # Calculate the total rent
        total_rent = monthly_rent * number_of_months
        
        # Display the result
        print("\n--- Rental Summary ---")
        print(f"Monthly rent: ${monthly_rent:,.2f}")
        print(f"Number of months: {number_of_months}")
        print(f"Total rent for {number_of_months} months: ${total_rent:,.2f}")
    except ValueError:
        print("Invalid input. Please enter valid numerical values.")

# Run the function
calculate_total_rent()