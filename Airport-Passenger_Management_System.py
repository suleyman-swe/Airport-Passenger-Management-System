class Passenger:
    def __init__(self,full_name,passport_number,ticket_number,seat_number,baggage_weight):
        self.full_name=full_name
        self.passport_number=passport_number
        if self.passport_number == "":
            raise ValueError("Passport number cannot be empty")
        self.ticket_number=ticket_number
        if self.ticket_number == "":
            raise ValueError("Ticket number cannot be empty")
        self.seat_number=seat_number
        self.baggage_weight=baggage_weight
        self.check_in=False
        self.boarding=False

    def show_passenger(self):
        print(f"Full Name | {self.full_name}")
        print(f"Passport number | {self.passport_number}")
        print(f"Ticket Number | {self.ticket_number}")
        print(f"Seat Number | {self.seat_number}")
        print(f"Baggage Weight | {self.baggage_weight}")
        print(f"Check In status | {self.check_in}")
        print(f"Boarding status | {self.boarding}")

    def Check_in(self):
        if self.check_in == False:
            self.check_in = True
        else:
            print("Passenger allready checked-in")

    def Board(self):
        if self.boarding == False:
            self.boarding = True
        else:
            print("Passenger allready Boarding.")

    def Seat_number(self):
        if self.check_in == True:
            if self.seat_number == "":
                seat = input("Please enter your seat number.").upper()
                if len(seat) > 3 :
                    print("Please enter a valid seat number")
                else:
                    if seat[-1] in ["A","B","C","D","E","F"]:
                        if seat[:-1].isdigit():
                            seat2 = int(seat[:-1])
                            if 1 <= seat2 <=30 :
                                self.seat_number = seat
                            else:
                                print("Please enter 1-30")
                        else:
                            print("Please enter a number")
                    else:
                        print("Please enter a A-F")
            else:
                print("You already choose your seat number")
        else:
            print("Please firstly do your check-in")


class Flight:
    def __init__(self,flight_number,destination,gate):
        self.flight_number=flight_number
        self.destination=destination
        self.gate=gate
        self.passenger_list=[]

    def add_passenger(self,new_passenger):
        for current_passenger in  self.passenger_list:
            if current_passenger.ticket_number == new_passenger.ticket_number:
                print("This ticket is already taken.")
                return
            else:
                if current_passenger.seat_number == new_passenger.seat_number:
                    print("This seat is already taken.")
                    return
        self.passenger_list.append(new_passenger)
        print("Passenger added successfully.")

    def check_in_passenger(self,ticket_number):
        for current_passenger in self.passenger_list:
            if current_passenger.ticket_number == ticket_number:
                current_passenger.Check_in()
                print("Check-in completed.")
                return
        print("Passenger not found.")

    def boarding_passenger(self,ticket_number):
        for current_passenger in self.passenger_list:
            if current_passenger.ticket_number == ticket_number:
                if current_passenger.check_in == False:
                    print("Passenger must complete check-in first.")
                    return
                else:
                    current_passenger.Board()
                    print("Boarding completed.")
                    return
        else:
            print("Passenger not found.")

    def find_passenger(self,ticket_number):
        for current_passenger in self.passenger_list:
            if current_passenger.ticket_number == ticket_number:
                current_passenger.show_passenger()
                return
        else:
            print("Passenger not found.")

    def remove_passenger(self,ticket_number):
        for current_passenger in self.passenger_list:
            if current_passenger.ticket_number == ticket_number:
                self.passenger_list.remove(current_passenger)
                print("Passenger removed successfully.")
                return
        else:
            print("Passenger not found.")
            
    def show_all_passengers(self):
        if len(self.passenger_list) == 0:
            print("No passengers found.")
        else:
            for current_passenger in self.passenger_list:
                current_passenger.show_passenger()
                print("---------------------------------")

flight = Flight("TK101", "Istanbul", "A12")

while True:
    print("""======== Airport Passenger Management System ========
1 = Add Passenger
2 = Check-in Passenger
3 = Choose Seat
4 = Boarding Passenger
5 = Find Passenger
6 = Remove Passenger
7 = Show All Passengers
8 = Exit""")

    try:
        choose = int(input("Please enter a menu number: "))
    except ValueError:
        print("Please enter a number.")
        continue

    if choose == 1:
        full_name = input("Please enter your full name: ").upper()
        passport_number = input("Please enter your passport number: ").upper()
        if passport_number == "":
            print("Passport number cannot be empty.")
            continue
        ticket_number = input("Please enter your ticket number: ").upper()
        if ticket_number == "":
            print("Ticket number cannot be empty.")
            continue

        try:
            baggage_weight = int(input("Please enter your baggage weight: "))
        except ValueError:
            print("Please enter a valid baggage weight.")
            continue

        new_passenger = Passenger(full_name,passport_number,ticket_number,"",baggage_weight)
        flight.add_passenger(new_passenger)

    elif choose == 2:
        ticket_number = input("Please enter your ticket number: ").upper()
        flight.check_in_passenger(ticket_number)

    elif choose == 3:
        ticket_number = input("Please enter your ticket number: ").upper()
        passenger_found = False

        for current_passenger in flight.passenger_list:
            if current_passenger.ticket_number == ticket_number:
                current_passenger.Seat_number()
                passenger_found = True
                break

        if passenger_found == False:
            print("Passenger not found.")

    elif choose == 4:
        ticket_number = input("Please enter your ticket number: ").upper()
        flight.boarding_passenger(ticket_number)

    elif choose == 5:
        ticket_number = input("Please enter your ticket number: ").upper()
        flight.find_passenger(ticket_number)

    elif choose == 6:
        ticket_number = input("Please enter your ticket number: ").upper()
        flight.remove_passenger(ticket_number)

    elif choose == 7:
        flight.show_all_passengers()

    elif choose == 8:
        print("Goodbye!")
        break

    else:
        print("Please enter a number between 1 and 8.")