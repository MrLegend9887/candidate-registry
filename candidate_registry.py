update_choice_map = {
    "1": "Name",
    "2": "Birth Date",
    "3": "Height",
    "4": "Weight",
    "5": "Blood Type",
    "6": "Country"
}

menu = '''
===== Astronaut Candidate Registry =====

1. Register Candidate
2. View All Candidates
3. Search Candidate
4. Update Candidate
5. Delete Candidate
6. Exit'''

def register_candidate():
    name = input("Enter the candidate's name: ")
    birth_date = input("Enter the candidate's birth date (DD-MM-YYYY): ")
    height = input("Enter the candidate's height (in cm): ")
    weight = input("Enter the candidate's weight (in kg): ")
    blood_type = input("Enter the candidate's blood type: ")
    country = input("Enter the candidate's country: ")
    
    with open("candidates.txt", "a") as file:
        file.write(f"{name},{birth_date},{height},{weight},{blood_type},{country}\n")
    print(f"Candidate {name} registered successfully!")

def all_candidates():
        with open("candidates.txt", "r") as file:
            for candidate in file:
                name, birth_date, height, weight, blood_type, country = candidate.strip().split(",")
                print(f"Name: {name}, Birth Date: {birth_date}, Height: {height} cm, Weight: {weight} kg, Blood Type: {blood_type}, Country: {country}")

def search_candidate():
    found = False
    while not found:
        search_name = input("Please enter a valid candidate name to search: ")
        with open("candidates.txt", "r") as file:
            for candidate in file:
                name, birth_date, height, weight, blood_type, country = candidate.strip().split(",")
                if name.lower() == search_name.lower():
                    print(f"Name: {name}, Birth Date: {birth_date}, Height: {height} cm, Weight: {weight} kg, Blood Type: {blood_type}, Country: {country}")
                    found = True
                    break
        if not found:
            print(f"No candidate found with the name {search_name}.")
    return name, birth_date, height, weight, blood_type, country, search_name

def update_candidate():
    search_name = search_candidate()[6]  # Get the search_name from the returned tuple
    while True:
        print("What You want to update?")
        update_choice = input('''
Enter your choice (1-6): 
1. Name
2. Birth Date
3. Height
4. Weight
5. Blood Type
6. Country
''').lower()
        if update_choice in update_choice_map:
            new_value = input(f"Enter the new {update_choice_map[update_choice]}: ")
            with open("candidates.txt", "r") as file:
                candidates = file.readlines()
            with open("candidates.txt", "w") as file:
                for candidate in candidates:
                    name, birth_date, height, weight, blood_type, country = candidate.strip().split(",")
                    if name.lower() == search_name.lower():
                        if update_choice == '1':
                            name = new_value
                        elif update_choice == '2':
                            birth_date = new_value
                        elif update_choice == '3':
                            height = new_value
                        elif update_choice == '4':
                            weight = new_value
                        elif update_choice == '5':
                            blood_type = new_value
                        elif update_choice == '6':
                            country = new_value
                    file.write(f"{name},{birth_date},{height},{weight},{blood_type},{country}\n")
                print(f"Candidate {search_name} updated successfully to {name},{birth_date},{height},{weight},{blood_type},{country}")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

def delete_candidate():
    search_name = search_candidate()[6]
    with open("candidates.txt", "r") as file:
                candidates = file.readlines()
    with open("candidates.txt", "w") as file:
        for candidate in candidates:
            name = candidate.strip().split(",")[0]
            if name.lower() == search_name.lower():
                continue
            file.write(candidate)  # Write this candidate to keep them
    print(f"{search_name} deleted successfully.")

while True:
    print(menu)
    user_choice = input("Enter your choice (1-6): ")
    if user_choice == '1':
        register_candidate()
    elif user_choice == '2':
        all_candidates()
    elif user_choice == '3':
        search_candidate()
    elif user_choice == '4':
        update_candidate()
    elif user_choice == '5':
        delete_candidate()
    elif user_choice == '6':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")