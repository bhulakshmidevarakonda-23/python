
# ============================================================
#           RAILWAY TICKET BOOKING SYSTEM
# ============================================================


# -------------------- USER ACCOUNTS --------------------

users = {}


# -------------------- TRAIN DETAILS --------------------

trains = {
    1: {
        "name": "Godavari Express",
        "from": "Vijayawada",
        "to": "Hyderabad",
        "coaches": {
            "Sleeper": {
                "fare": 500,
                "seats": 50
            },
            "AC 3 Tier": {
                "fare": 900,
                "seats": 30
            },
            "AC 2 Tier": {
                "fare": 1300,
                "seats": 20
            }
        }
    },

    2: {
        "name": "Charminar Express",
        "from": "Vijayawada",
        "to": "Chennai",
        "coaches": {
            "Sleeper": {
                "fare": 600,
                "seats": 45
            },
            "AC 3 Tier": {
                "fare": 1000,
                "seats": 25
            },
            "AC 2 Tier": {
                "fare": 1500,
                "seats": 15
            }
        }
    },

    3: {
        "name": "Krishna Express",
        "from": "Vijayawada",
        "to": "Bangalore",
        "coaches": {
            "Sleeper": {
                "fare": 800,
                "seats": 40
            },
            "AC 3 Tier": {
                "fare": 1200,
                "seats": 20
            },
            "AC 2 Tier": {
                "fare": 1700,
                "seats": 10
            }
        }
    }
}


# -------------------- BOOKINGS --------------------

bookings = []

booking_id = 1001


# ============================================================
#                   CREATE ACCOUNT
# ============================================================

def create_account():

    print("\n========== CREATE ACCOUNT ==========")

    username = input("Enter Username: ")

    if username in users:
        print("Username already exists!")
        return

    password = input("Enter Password: ")

    users[username] = password

    print("\nAccount created successfully!")
    print("You can now login.")


# ============================================================
#                        LOGIN
# ============================================================

def login():

    print("\n========== LOGIN ==========")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username in users and users[username] == password:

        print("\nLogin Successful!")
        print("Welcome", username)

        return username

    else:

        print("\nInvalid Username or Password!")

        return None


# ============================================================
#                 SHOW AVAILABLE TRAINS
# ============================================================

def show_trains():

    print("\n===================================")
    print("        AVAILABLE TRAINS")
    print("===================================")

    for train_no, train in trains.items():

        print("\nTrain Number :", train_no)
        print("Train Name   :", train["name"])
        print("From         :", train["from"])
        print("To           :", train["to"])


# ============================================================
#                 SHOW AVAILABLE COACHES
# ============================================================

def show_coaches(train_no):

    train = trains[train_no]

    print("\n===================================")
    print("        AVAILABLE COACHES")
    print("===================================")

    print("Train Name:", train["name"])

    coach_number = 1

    for coach_name, details in train["coaches"].items():

        print("\n", coach_number, ".", coach_name)
        print("Fare            : Rs.", details["fare"])
        print("Available Seats : ", details["seats"])

        coach_number += 1


# ============================================================
#                      BOOK TICKET
# ============================================================

def book_ticket(username):

    global booking_id

    print("\n========== BOOK TICKET ==========")

    show_trains()

    try:

        train_no = int(input("\nEnter Train Number: "))

        if train_no not in trains:
            print("Invalid Train Number!")
            return

        # Show coaches
        show_coaches(train_no)

        coach_choice = int(
            input("\nSelect Coach Number: ")
        )

        coach_list = list(
            trains[train_no]["coaches"].keys()
        )

        if coach_choice < 1 or coach_choice > len(coach_list):

            print("Invalid Coach Selection!")
            return

        coach_name = coach_list[coach_choice - 1]

        coach = trains[train_no]["coaches"][coach_name]

        # Check seat availability
        if coach["seats"] <= 0:

            print("Sorry! No seats available in this coach.")
            return

        # Passenger Details
        print("\n========== PASSENGER DETAILS ==========")

        passenger_name = input("Passenger Name: ")

        age = int(
            input("Passenger Age: ")
        )

        gender = input(
            "Passenger Gender: "
        )

        journey_date = input(
            "Journey Date (DD-MM-YYYY): "
        )

        # Generate seat number
        seat_number = coach["seats"]

        # Store booking details
        booking = {

            "booking_id": booking_id,

            "username": username,

            "passenger_name": passenger_name,

            "age": age,

            "gender": gender,

            "journey_date": journey_date,

            "train_no": train_no,

            "train_name": trains[train_no]["name"],

            "from": trains[train_no]["from"],

            "to": trains[train_no]["to"],

            "coach": coach_name,

            "seat_number": seat_number,

            "fare": coach["fare"]
        }

        bookings.append(booking)

        # Reduce available seat
        coach["seats"] -= 1

        # Show ticket confirmation
        print("\n===================================")
        print("     TICKET BOOKED SUCCESSFULLY")
        print("===================================")

        print("Booking ID  :", booking_id)
        print("Passenger   :", passenger_name)
        print("Train       :", trains[train_no]["name"])
        print(
            "Route       :",
            trains[train_no]["from"],
            "-->",
            trains[train_no]["to"]
        )
        print("Coach       :", coach_name)
        print("Seat Number :", seat_number)
        print("Journey Date:", journey_date)
        print("Fare        : Rs.", coach["fare"])

        booking_id += 1

    except ValueError:

        print("\nPlease enter valid details!")


# ============================================================
#                    VIEW MY BOOKINGS
# ============================================================

def view_bookings(username):

    found = False

    print("\n===================================")
    print("          MY BOOKINGS")
    print("===================================")

    for booking in bookings:

        if booking["username"] == username:

            found = True

            print("\n-----------------------------------")

            print("Booking ID :", booking["booking_id"])

            print("Passenger  :", booking["passenger_name"])

            print("Age        :", booking["age"])

            print("Gender     :", booking["gender"])

            print("Train      :", booking["train_name"])

            print(
                "Route      :",
                booking["from"],
                "-->",
                booking["to"]
            )

            print("Coach      :", booking["coach"])

            print("Seat No    :", booking["seat_number"])

            print("Journey Date:", booking["journey_date"])

            print("Fare       : Rs.", booking["fare"])

    if not found:

        print("\nNo bookings found!")


# ============================================================
#                      CANCEL TICKET
# ============================================================

def cancel_ticket(username):

    print("\n========== CANCEL TICKET ==========")

    try:

        ticket_id = int(
            input("Enter Booking ID to Cancel: ")
        )

        for booking in bookings:

            # Check Booking ID and User
            if (
                booking["booking_id"] == ticket_id
                and booking["username"] == username
            ):

                train_no = booking["train_no"]

                coach_name = booking["coach"]

                # Return seat to coach
                trains[train_no]["coaches"][coach_name]["seats"] += 1

                # Remove booking
                bookings.remove(booking)

                print("\n===================================")
                print("   TICKET CANCELLED SUCCESSFULLY")
                print("===================================")

                print("Booking ID:", ticket_id)

                print(
                    "Seat is now available for booking."
                )

                return

        print("\nBooking not found!")

    except ValueError:

        print("Please enter a valid Booking ID!")


# ============================================================
#                        USER MENU
# ============================================================

def user_menu(username):

    while True:

        print("\n===================================")
        print("     RAILWAY TICKET BOOKING SYSTEM")
        print("===================================")

        print("1. View Available Trains")

        print("2. View Available Coaches")

        print("3. Book Ticket")

        print("4. View My Bookings")

        print("5. Cancel Ticket")

        print("6. Logout")

        choice = input(
            "\nEnter Your Choice: "
        )

        # View Trains
        if choice == "1":

            show_trains()

        # View Coaches
        elif choice == "2":

            show_trains()

            try:

                train_no = int(
                    input(
                        "\nEnter Train Number: "
                    )
                )

                if train_no in trains:

                    show_coaches(train_no)

                else:

                    print("Invalid Train Number!")

            except ValueError:

                print("Please enter a valid number!")

        # Book Ticket
        elif choice == "3":

            book_ticket(username)

        # View Bookings
        elif choice == "4":

            view_bookings(username)

        # Cancel Ticket
        elif choice == "5":

            cancel_ticket(username)

        # Logout
        elif choice == "6":

            print("\nLogged out successfully!")

            break

        else:

            print(
                "\nInvalid Choice! Please try again."
            )


# ============================================================
#                        MAIN MENU
# ============================================================

while True:

    print("\n===================================")
    print("   RAILWAY TICKET BOOKING SYSTEM")
    print("===================================")

    print("1. Create Account")

    print("2. Login")

    print("3. Exit")

    choice = input(
        "\nEnter Your Choice: "
    )

    # Create Account
    if choice == "1":

        create_account()

    # Login
    elif choice == "2":

        username = login()

        if username:

            user_menu(username)

    # Exit
    elif choice == "3":

        print(
            "\nThank You for using Railway Ticket Booking System!"
        )

        break

    else:

        print(
            "\nInvalid Choice! Please try again."
        )
