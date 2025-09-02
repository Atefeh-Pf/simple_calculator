def add(x,y):
    return x+y
def substract(x,y):
    return x-y
def multiply (x,y):
    return x*y
def devide (x,y):
    if y==0:
        return "Error: Division by zero!"
    return x/y

def main():
    print("Welcome to the simple calculator!")
    print("Options:")        
    print("1: Add")
    print("2: Subtract")
    print("3: Multiply")
    print("4: Divide")
    choice = input ("Choose an option (1/2/3/4): ")
    numberx = float(input("Enter the first number (x):"))
    numbery = float(input("Enter the second number (y):"))

    if choice == 1:print ("Result: ", add(numberx,numbery))
    elif choice == 2:print ("Result: ", substract(numberx,numbery))
    elif choice == 3:print ("Result: ", multiply(numberx,numbery))
    elif choice == 4:print ("Result: ", devide(numberx,numbery))
    else:  print ("Invalid option!")      

if __name__ == "__main__":
    main()