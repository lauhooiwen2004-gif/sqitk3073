import function as func

CSV_FILENAME = "malaysian_tax_records.csv"

def main():
    print("=" * 45)
    print("WELCOME TO MALAYSIAN TAX INPUT PROGRAM")
    print("=" * 45)

    while True:
        print("1.Login/Register")
        print("2.View Records")
        print("3.Exit")
        choice = input("Please select an option: ")
        if choice == '1':
            registered = input("Are you already registered? (yes/no): ")

            if registered == 'no':
                ic_number = input("Enter your 12-digit IC Number: ").strip()
                print("\n--- Login to Enter the Program ---")
                password = input("Confirm your password to enter (Last 4 digits of your IC): ")

            else:
                print("\n--- Login Section ---")
                ic_number = input("Enter your 12-digit IC Number: ")
                password = input("Enter your password (Last 4 digits of your IC): ")


            if func.verify_user(ic_number, password):
                print("\n✅ Verification Successful! Access Granted.")

                try:
                    income = float(input("Enter your Annual Income (RM): "))
                    relief = float(input("Enter your Tax Relief Amount (RM): "))
                except ValueError:
                    print("❌ Error: Income and Tax Relief must be numeric values.")
                    continue


                tax_payable = func.calculate_tax(income, relief)
                print("-" * 40)
                print(f"Tax Payable to LHDN: RM {tax_payable:.2f}")
                print("-" * 40)


                user_data = {
                    "Password_IC": ic_number,
                    "Income": income,
                    "Tax_Relief": relief,
                    "Tax_Payable": tax_payable
                }

                func.save_to_csv(user_data, CSV_FILENAME)

            else:
                print("❌ Verification Failed! Invalid IC length or password does not match the last 4 digits.")

        elif choice == '2':
            print("--- Displaying Tax Records (Pandas DataFrame) ---")
            df = func.read_from_csv(CSV_FILENAME)
            if df is not None:
                print(df.to_string(index=False))
            else:
                print("📭 No records found. The CSV file is empty or does not exist.")

        elif choice == '3':
            print("Thank you!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()