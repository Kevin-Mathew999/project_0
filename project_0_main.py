from project_0 import Ecommerce_Advisor

def main():
    print("------ L O A D I N G  E C O M M E R C E   A D V I S O R ------")
    print("\nFinancial Freedom Awaits You! \n")

    app = Ecommerce_Advisor()

    while True:
        print("\nHow shall you proceed?:")
        print("\n1. Analyze a new niche")
        print("\n2. List all analyzed niches")
        print("\n3. Exit")

        choice = input(" Enter your choice (1-3): ").strip()

        if choice == '1':
            niche = input("Enter the niche you want to analyze: ").strip()
            if niche:
                app.add_entry(niche)
                app.save_data()
            else:
                print("Niche cannot be empty.")
        
        elif choice == '2':
            app.display_data()
        
        elif choice == '3':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number 1-3 .")

if __name__ == "__main__":
    main()