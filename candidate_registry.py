name = input("Enter the candidate's name: ")
birth_date = input("Enter the candidate's birth date (DD-MM-YYYY): ")
height = input("Enter the candidate's height (in cm): ")
weight = input("Enter the candidate's weight (in kg): ")
blood_type = input("Enter the candidate's blood type: ")
country = input("Enter the candidate's country: ")

with open("candidates.txt", "a") as file:
    file.write(f"{name},{birth_date},{height},{weight},{blood_type},{country}\n")
with open("candidates.txt", "r") as file:
    candidates = file.readlines()
    print("Current candidates in the registry:")
    for candidate in candidates:
        print(candidate.strip())