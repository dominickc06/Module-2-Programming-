"""
Name: Dominick Childress
File: qualifications.py
the program checks the GPA and
prints whether the student qualifies for the dean's list
(GPA >= 3.5) or the honor roll (GPA >= 3.25)
"""


def main():
    print("Student GPA Checker")
    print("Enter 'ZZZ' as the last name at any time to quit.\n")

    while True:
        last_name = input("Enter student's last name (or ZZZ to quit): ").strip()

        if last_name.upper() == "ZZZ":
            print("\nNo more records to process. Goodbye!")
            break

        first_name = input("Enter student's first name: ").strip()

        while True:
            gpa_input = input("Enter student's GPA: ").strip()
            try:
                gpa = float(gpa_input)
                break
            except ValueError:
                print("Invalid GPA. Please enter a numeric value (e.g., 3.75).")

        print(f"\nResults for {first_name} {last_name} (GPA: {gpa}):")

        if gpa >= 3.5:
            print(f"  Congrats! {first_name} {last_name} has made the Dean's List.")
        elif gpa >= 3.25:
            print(f"  Congrats! {first_name} {last_name} has made the Honor Roll.")
        else:
            print(f" Sorry, {first_name} {last_name} did not qualify for the Dean's List or Honor Roll.")

        print()  


if __name__ == "__main__":
    main()