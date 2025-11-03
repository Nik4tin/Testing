from colorama import Fore, Style, init


init(autoreset=True)

print(Fore.CYAN + "=" * 40)
print(Fore.BLUE + "     STUDENT GRADE CALCULATOR")
print(Fore.CYAN + "=" * 40 + "\n")


first_name = input(Fore.LIGHTBLUE_EX + "Enter First Name: ")
last_name = input(Fore.LIGHTBLUE_EX + "Enter Last Name: ")


print(Fore.CYAN + "\nEnter your grades below:")
science = float(input("Science: "))
math = float(input("Math: "))
english = float(input("English: "))
filipino = float(input("Filipino: "))
ict = float(input("ICT: "))
pe = float(input("PE: "))


grades = [science, math, english, filipino, ict, pe]


gwa = round(sum(grades) / len(grades), 2)


print(Fore.CYAN + "\n" + "=" * 40)
print(Fore.BLUE + f"Student Name: {first_name} {last_name}")
print(Fore.CYAN + "-" * 40)
print(Fore.LIGHTBLUE_EX + f"Science:  {science}")
print(Fore.LIGHTBLUE_EX + f"Math:     {math}")
print(Fore.LIGHTBLUE_EX + f"English:  {english}")
print(Fore.LIGHTBLUE_EX + f"Filipino: {filipino}")
print(Fore.LIGHTBLUE_EX + f"ICT:      {ict}")
print(Fore.LIGHTBLUE_EX + f"PE:       {pe}")
print(Fore.CYAN + "-" * 40)
print(Fore.BLUE + f"Your General Weighted Average is: {gwa}")
print(Fore.CYAN + "=" * 40 + Style.RESET_ALL)
