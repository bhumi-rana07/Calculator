def add (a,b):
        return a +b
def subtract (a,b):
        return a - b
def multiply (a,b):
        return a * b
def divide (a,b):
        if b ==0:
                return "error:division by zero"
        return a/b
def calculator():
        while True:
                print("select operation:")
                print("1.add")
                print("2.subtract")
                print("3.multiply")
                print("4.divide")
                print("5.exit")
                choice = input("enter choice: ")
                if choice == '5':
                        print("exiting calculator...")
                        break
                a = eval(input("enter first number:"))
                b = eval(input("enter second number:"))
                if choice == '1':
                        print("result:", add(a,b))
                elif choice == '2':
                        print ("result:", subtract(a,b))
                elif choice == '3':
                        print("result:", multiply(a,b))
                elif choice == '4':
                        print("result:", divide(a,b))
                else:
                        print("invalid choice")
calculator() 
