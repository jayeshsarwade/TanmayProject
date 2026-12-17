from datetime import datetime
import math
parked_vehicles = []
parking_history =[]

print("======================================")
print("      VEHICLE PARKING MANAGEMENT")
print("======================================")

while True:

    print("\n1. Park a Vehicle")
    print("2. Display Parked Vehicles")
    print("3. Search Vehicle")
    print("4. Remove Vehicle")
    print("5. Check Available Slots")
    print("6. Calculate Parking Charges")
    print("7. Display Parking History")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n--- PARK A VEHICLE ---")

        vehicle_number = input("Enter vehicle number: ")
        owner_name = input("Enter owner's name: ")
    
        vehicle_type = input("Enter vehicle type (Car/Bike): ")

        if vehicle_type.lower() not in ["car", "bike"]:

            print("Invalid vehicle type!")

        else:

            vehicle = {
                "number": vehicle_number,
                "owner": owner_name,
                "type": vehicle_type,
                "entry_time":datetime.now()
             }

            parked_vehicles.append(vehicle)

            print("\nVehicle parked successfully!")
            print("Vehicle Number:", vehicle_number)
            print("Owner Name:", owner_name)
            print("Vehicle Type:", vehicle_type)

    elif choice == "2":

        print("\n--- DISPLAY PARKED VEHICLES ---")
    
        if len(parked_vehicles) == 0:
            print("No vechiles are currently parked.")

        else:
            for i, vechile in enumerate(parked_vehicles,start=1) : 
                print("\nVechile", i) 
                print("Vehicle Number:",vehicle["number"])
                print("Owner Name:", vehicle["owner"])
                print("Vehicle Type:", vehicle["type"])

    elif choice == "3":

        print("\n--- SEARCH VEHICLE ---")

        search_number = input("Enter vehicle number to search: ")

        found = False

        for vehicle in parked_vehicles:

            if vehicle["number"].lower() == search_number.lower():

                print("\nVehicle Found!")
                print("Vehicle Number:", vehicle["number"])
                print("Owner Name:", vehicle["owner"])
                print("Vehicle Type:", vehicle["type"])

                found = True
                break

        if found == False:
            print("Vehicle not found!")

    elif choice == "4":

        vehicle_number = input("Enter vehicle number to remove: ")

        vehicle_found = False

        for vehicle in parked_vehicles:

            if vehicle["number"].lower() == vehicle_number.lower():

                exit_time = datetime.now()
                entry_time = vehicle["entry_time"]

                duration = exit_time-entry_time

                total_minutes = max(1, math.ceil(duration.total_seconds() / 60))

                parking_fee = total_minutes * 1

                completed_vehicle = vehicle.copy()

                completed_vehicle["exit_time"] = exit_time
                completed_vehicle["total_minutes"] = total_minutes
                completed_vehicle["parking_fee"] = parking_fee

                parking_history.append(completed_vehicle)

                parked_vehicles.remove(vehicle)

                print("\nVehicle Removed Successfully!")
                print("--------------------------------")
                print("Vehicle Number:", vehicle["number"])
                print("Entry Time:", entry_time.strftime("%d-%m-%Y %I:%M:%S %p"))
                print("Exit Time:", exit_time.strftime("%d-%m-%Y %I:%M:%S %p"))
                print("Total Parking Minutes:", total_minutes)
                print("Total Parking Charges: Rs.", parking_fee)

                vehicle_found = True
                break

        if not vehicle_found:
            print("Vehicle not found!")

        print("\n--- REMOVE VEHICLE ---")

        remove_number = input("Enter vehicle number to remove: ")

        found = False

        for vehicle in parked_vehicles:

            if vehicle["number"].lower() == remove_number.lower():

                parked_vehicles.remove(vehicle)

                print("\nVehicle removed successfully!")
                print("Removed Vehicle:", remove_number)

                found = True
                break

        if found == False:
            print("Vehicle not found!")

    elif choice == "5":

        print("\n--- PARKING SLOT AVAILABILITY ---")

        total_slots = 10
        occupied_slots = len(parked_vehicles)
        available_slots = total_slots - occupied_slots

        print("Total Parking Slots:", total_slots)
        print("Occupied Slots:", occupied_slots)
        print("Available Slots:", available_slots)

        if available_slots == 0:
            print("Parking Full! No slots available.")

        else:
            print("Parking slots are available.")

    elif choice == "6":

        vehicle_number = input("Enter vehicle number: ")

        vehicle_found = False

        for vehicle in parked_vehicles:

            if vehicle["number"].lower() == vehicle_number.lower():

                print("Vehicle is still parked.")
                print("Charges will be calculated after removal.")

                vehicle_found = True
                break

        if not vehicle_found:

            for vehicle in parking_history:

                if vehicle["number"].lower() == vehicle_number.lower():

                    print("\nParking Bill Found!")
                    print("--------------------")
                    print("Vehicle Number:", vehicle["number"])
                    print("Entry Time:", vehicle["entry_time"].strftime("%d-%m-%Y %I:%M:%S %p"))
                    print("Exit Time:", vehicle["exit_time"].strftime("%d-%m-%Y %I:%M:%S %p"))
                    print("Total Parking Minutes:", vehicle["total_minutes"])
                    print("Parking Charges: Rs.", vehicle["parking_fee"])

                    vehicle_found = True
                    break

        if not vehicle_found:
            print("No parking record found!")

    elif choice == "7":

        print("\n--- PARKING HISTORY ---")
        print("Parking History feature coming next.")

    elif choice == "8":

        print("\nThank you for using Vehicle Parking Management System!")
        break

    else:

        print("\nInvalid choice! Please enter a number from 1 to 8.")
        