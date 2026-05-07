def hello():
    print("hello world")

name = input("what is your name?")
hello()
print(name)


#passing values to functions
def hello(to):
    print("hello,",to)

name = input("Enter your name here").title()
hello(name)


#default values
def hello(to="world"):
    print("hello,",to)

name = input("can you please write your name")
hello(name)

hello()