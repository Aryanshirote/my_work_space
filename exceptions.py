class AgeTooLowException(Exception):

    def __init__(self, msg):
        self.message = msg
        super().__init__(msg)

class AgeTooHighException(Exception):

    def __init__(self, msg):
        self.message = msg
        super().__init__(msg)

age = int(input("Enter your Age: "))
try:
    if age<18:
        raise  AgeTooLowException("Age must be above 18 to enter the Pune RTO Portal")
    elif age>75:
        raise AgeTooHighException("Age must be below 75 to enter the Pune RTO Portal")
    else:
        print("Welcome to Pune RTO Portal")

except (AgeTooHighException,AgeTooLowException) as e:
    if age<18:
        print(AgeTooLowException,e)
    else:
        print(AgeTooHighException,e)


        