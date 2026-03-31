import datetime

class LibrarySystem:
    def __init__(self):
        self.books = []
        self.members = {}
        self.users = {"admin": "admin", "user": "user"}
        self.issued_books = []

    # ---------------- LOGIN ----------------
    def login(self):
        user_id = input("Enter User ID: ")
        password = input("Enter Password: ")

        if user_id in self.users and self.users[user_id] == password:
            print("Login Successful")
            return user_id
        else:
            print("Invalid credentials")
            return None

    # ---------------- MENUS ----------------
    def admin_menu(self):
        while True:
            print("\n--- ADMIN MENU ---")
            print("1. Maintenance")
            print("2. Transactions")
            print("3. Reports")
            print("4. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                self.maintenance_menu()
            elif choice == "2":
                self.transactions_menu()
            elif choice == "3":
                self.reports_menu()
            elif choice == "4":
                break
            else:
                print("Invalid choice")

    def user_menu(self):
        while True:
            print("\n--- USER MENU ---")
            print("1. Transactions")
            print("2. Reports")
            print("3. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                self.transactions_menu()
            elif choice == "2":
                self.reports_menu()
            elif choice == "3":
                break
            else:
                print("Invalid choice")

    # ---------------- MAINTENANCE ----------------
    def maintenance_menu(self):
        while True:
            print("\n--- MAINTENANCE ---")
            print("1. Add Membership")
            print("2. Add Book")
            print("3. User Management")
            print("4. Back")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_membership()
            elif choice == "2":
                self.add_book()
            elif choice == "3":
                self.add_user()
            elif choice == "4":
                break

    def add_membership(self):
        name = input("Enter Name: ")
        duration = input("Select duration (6m/1y/2y): ")

        if not name or duration not in ["6m", "1y", "2y"]:
            print("All fields mandatory!")
            return

        self.members[name] = {
            "duration": duration,
            "status": "active"
        }

        print("Membership added successfully")

    def add_book(self):
        name = input("Enter Book Name: ")
        author = input("Enter Author: ")

        if not name or not author:
            print("All fields mandatory!")
            return

        self.books.append({
            "name": name,
            "author": author,
            "available": True
        })

        print("Book added successfully")

    def add_user(self):
        name = input("Enter User Name: ")

        if not name:
            print("Name is mandatory")
            return

        self.users[name] = "user"
        print("User added successfully")

    # ---------------- TRANSACTIONS ----------------
    def transactions_menu(self):
        while True:
            print("\n--- TRANSACTIONS ---")
            print("1. Check Availability")
            print("2. Issue Book")
            print("3. Return Book")
            print("4. Back")

            choice = input("Enter choice: ")

            if choice == "1":
                self.check_availability()
            elif choice == "2":
                self.issue_book()
            elif choice == "3":
                self.return_book()
            elif choice == "4":
                break

    def check_availability(self):
        name = input("Enter Book Name: ")

        if not name:
            print("Enter valid input!")
            return

        found = False
        for book in self.books:
            if book["name"] == name:
                found = True
                print(f"Available: {book['available']}")

        if not found:
            print("Book not found")

    def issue_book(self):
        name = input("Enter Book Name: ")
        user = input("Enter User Name: ")

        if not name or not user:
            print("All fields mandatory!")
            return

        today = datetime.date.today()

        for book in self.books:
            if book["name"] == name and book["available"]:
                return_date = today + datetime.timedelta(days=15)

                self.issued_books.append({
                    "book": name,
                    "user": user,
                    "issue_date": today,
                    "return_date": return_date
                })

                book["available"] = False
                print(f"Issued successfully. Return by {return_date}")
                return

        print("Book not available")

    def return_book(self):
        name = input("Enter Book Name: ")

        if not name:
            print("Mandatory field!")
            return

        today = datetime.date.today()

        for record in self.issued_books:
            if record["book"] == name:
                fine = 0

                if today > record["return_date"]:
                    days = (today - record["return_date"]).days
                    fine = days * 10

                print(f"Fine: ₹{fine}")

                if not self.pay_fine(fine):
                    return

                self.issued_books.remove(record)

                for book in self.books:
                    if book["name"] == name:
                        book["available"] = True

                print("Book returned successfully")
                return

        print("Invalid book")

    def pay_fine(self, fine):
        if fine > 0:
            choice = input("Pay fine? (yes/no): ")
            if choice != "yes":
                print("Fine payment required!")
                return False
        return True

    # ---------------- REPORTS ----------------
    def reports_menu(self):
        print("\n--- REPORTS ---")
        print("Books:", self.books)
        print("Members:", self.members)
        print("Issued Books:", self.issued_books)


# ---------------- RUN SYSTEM ----------------
system = LibrarySystem()

# sample data
system.books.append({"name": "Python", "author": "John", "available": True})
system.members["Deepak"] = {"duration": "6m", "status": "active"}

role = system.login()

if role == "admin":
    system.admin_menu()
elif role == "user":
    system.user_menu()
