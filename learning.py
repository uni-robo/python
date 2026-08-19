RUN_OLD_CODE = False
if RUN_OLD_CODE:
    age = 42
    if age >= 18:
        print("你已经成年")

    name="Andy"
    age=42
    is_student = False

    print(name)
    print(age)
    print(is_student)

    age = 16
    if age >= 18:
        print("你已经成年")
    else:
        print("你还未成年")

    age = 42
    if age == 42:
        print("年龄是42")

    age = 20
    if age != 18:
        print("年龄不是18")

    age = 18
    if age == 18:
        print("age is 18")

    age = 20
    if age != 18:
        print("your age is not 18")

    temp=40
    celsius="\u2103"

    if temp>39:
        print(f"current temp: {temp}{celsius}")
        print("temperature is too high, turn on the fan, turn on cooling system")
    else:
        print(f"current temperature: {temp}{celsius}")
        print("temperature is normal, fan keep off")

    temp = 25
    celsius = "\u2103"

    if temp > 39:
        print(f"current temp: {temp}{celsius}")
        print("temperature is too high, turn on the fan, turn on cooling system")
    else:
        print(f"current temperature: {temp}{celsius}")
        print("temperature is normal, fan keep off")


    def check_temperature(param):
        pass


    check_temperature(40)
    check_temperature(25)

    temp = 45
    celsius = "\u2103"

    print(f"Current Temperature:{temp}{celsius}")

    if temp >= 40:
        print("DANGER! Shut down the system")
    elif temp >= 30:
        print("Temperature is high")
    else:
        print("Temperature is normal")

    temp = 35
    celsius = "\u2103"

    print(f"Current Temperature:{temp}{celsius}")

    if temp >= 40:
        print("DANGER! Shut down the system")
    elif temp >= 30:
        print("Temperature is high")
    else:
        print("Temperature is normal")

    temp = 20
    celsius = "\u2103"

    print(f"Current Temperature:{temp}{celsius}")

    if temp >= 40:
        print("DANGER! Shut down the system")
    elif temp >= 30:
        print("Temperature is high")
    else:
        print("Temperature is normal")

    temp = 45.5
    celsius = "\u2103"
    print(f"Current Temperature = {temp}{celsius}")

    if temp>=45:
        print("DANGER, shut down system")
    elif temp>=40:
        print("WARNING, temperature is high")
    else:
        print("Temperature is normal")

    temp = 40.5
    celsius = "\u2103"
    print(f"Current Temperature = {temp}{celsius}")

    if temp>=45:
        print("DANGER, shut down system")
    elif temp>=40:
        print("WARNING, temperature is high")
    else:
        print("Temperature is normal")

    temp = 39.5
    celsius = "\u2103"
    print(f"Current Temperature = {temp}{celsius}")

    if temp>=45:
        print("DANGER, shut down system")
    elif temp>=40:
        print("WARNING, temperature is high")
    else:
        print("Temperature is normal")

    for i in range(5):
        print("Hello")

    for i in range(5):
        print(i)

    for i in range(5):
        print(f"This is the {i}th time")

    for i in range(5):
        print(f"This is the {i+1}th time")

    for i in range(10):
        print(i+1)

    for i in range(1,6):
        print(i)

    for i in range(5,11):
        print(i)

    for i in range(0,10,2):
        print(i)

    for num in range(1,10,3):
        print(num)

    for x in range(2,22,2):
        print(x)

    for i in range(1,6):
        print(i*2)

    for i in range(1,6):
        print(i**2)

    age=1

    while age<=5:
        print(age)
        age=age+1

    age=1
    while age<=5:
        print(age)
        age=age+2

    age=1
    while age<=3:
        print(age)
        age=age+1

    a=2
    while a<15:
        print(a)
        a=a+4

    battery=25
    while battery>20:
        print(f"Continue work. Current battery level:{battery}%.")
        # Simulate power draw; otherwise, the loop will never terminate.
        battery-=1
    print("Battery low. Stopping operation.")

    fuel=35
    FUEL_THRESHOLD=30
    max_iter=100
    count=0
    while fuel>FUEL_THRESHOLD and count<max_iter:
        print(f"Current fuel level:{fuel}%.")
        fuel-=1
        count+=1
    if count>=max_iter:
        print("Error: Loop safety limit triggered!")
    else:
        print("Fuel low.")

    a=10
    while a>=1:
        print(a)
        a-=1

    n=10
    while n>4:
        print(n)
        n-=1

    k=2
    while k<9:
        print(k)
        k+=1

    x=10
    while x>0:
        print(x)
        x-=1

    for x in range(10,0,-1):
        print(x)

    temp=41

    def check_temperature(temp):
        if temp>=40:
            print("DANGER")
        elif temp>=30:
            print("Temperature is high")
        else:
            print("Temperature is normal")

    check_temperature(31)

    def hello(name):
        print(f"HELLO {name}")
    hello("Andy")
    hello("John")
    hello("Olivia")

    def greet(name):
        print(f"Hello,{name}!")
    greet("Andy")
    greet("Tom")

    def add(a,b):
        return a+b
    result=add(10,20)
    print(result)

    def add(a,b):
        return a+b
    result=add(10,20)
    print(result)

    def add(a:10,b:20):
        print(a+b)

    def add(a,b):
        return a+b
    result=add(10,20)
    print(result*2)

    def multiply(a,b):
        return a*b
    result=multiply(5,6)
    print(result)

    def check_temp(temp):
        celsius="\u2103"
        print(f"Current Temperature:{temp}{celsius}")
        if temp>=40:
            print("Danger! Shut down the system")
        elif temp>=30:
            print("Temperature is high")
        else:
            print("Temperature is normal")

    check_temp(45)
    check_temp(35)
    check_temp(20)

    def check_temp(temp):
        celsius="\u2103"
        print(f"Current Temperature:{temp}{celsius}")
        if temp>=40:
            print("DANGER!")
        elif temp>=30:
            print("Warning!")
        else:
            print("Normal")
    check_temp(45)
    check_temp(35)
    check_temp(25)

    print("Hello")

    temperatures=[25,35,42,28,45]
    print(temperatures)

    temperatures=[25,35,42,28,45]
    print(temperatures[3])

    temperatures=[25,35,42,28,45]
    for temp in temperatures:
        print(temp)

    temperatures=[25,35,42,28,45]
    for temp in temperatures:
        if temp>=40:
            print("Danger")
        elif temp>=30:
            print("High")
        else:
            print("Normal")

    temperatures=[25,35,42,28,45]
    celsius="\u2103"
    for temp in temperatures:
        if temp>=40:
            print(f"{temp}{celsius}:Danger")
        elif temp>=30:
            print(f"{temp}{celsius}:High")
        else:
            print(f"{temp}{celsius}:Normal")

    temperatures=[25,35,42]
    temperatures.append(32)
    temperatures.append(35)
    temperatures.append(42)
    print(temperatures)

    numbers=[10,20]
    numbers.append(30)
    numbers.append(40)
    numbers.append(50)
    print(numbers)

    temperatures=[25,35,42,28,45]
    temperatures.remove(42)
    print(temperatures)

    temperatures=[25,35,42,28,45]
    temperatures.pop(2)
    print(temperatures)

    numbers=[100, 200, 300, 400, 500]
    numbers.pop(1)
    print(numbers)

    numbers=[10,20,30,40,50]
    numbers.pop(2)
    numbers.append(99)
    print(numbers)

    numbers=[10,20,30,40,50]
    numbers[2]=99
    print(numbers)

    fruits=["apple","banana","orange"]
    fruits[1]="grape"
    print(fruits)

    fruits=["apple","banana","orange"]
    print(len(fruits))

    temperatures=[25,35,42,28,45]
    print(len(temperatures))
    print(100 in temperatures)
    if 42 in temperatures:
        print("Found 42")
    else:
        print("42 was not found")

    numbers=[10,20,30,40,50]
    print(len(numbers))
    if 30 in numbers:
        print("Found")
    else:
        print("Not Found")
    if 100 not in numbers:
        print("100 not in numbers")

    names=["Andy","Tom","Jack"]
    print(len(names))
    if "Peter" not in names:
        print("Peter is not in list")

    numbers=[50,10,40,20,30]
    numbers.sort()
    print(numbers)
    numbers.sort(reverse=True)
    print(numbers)

    temperatures=[35,20,45,28,40,15]
    temperatures.sort()
    print(temperatures)
    temperatures.sort(reverse=True)
    print(temperatures)
    print(numbers[1:4])

    fruits=["apple","banana","orange","grape","mango"]
    print(fruits[1:4])

    robot={
        "name":"Robot-01",
        "temperature":35,
        "battery":80,
        "is_running":True
    }
    print(robot["name"])
    print(robot["temperature"])
    print(robot["is_running"])

    robot["battery"]=60
    print(robot)

    robot["speed"]=5
    print(robot)

    robot["battery"]=50
    robot["speed"]=10
    print(robot)

    robot={
        "name":"Robot-01",
        "battery":15,
        "is_running":True
    }
    if robot["battery"]>=20:
        robot["is_running"]=True
        print("Keep working")
    else:
        robot["is_running"]=False
        print("Go charging")
    print(robot)

    robot={
        "name":"Robot-01",
        "battery":80,
        "is_running":True
    }
    if robot["battery"]>=20:
        robot["is_running"]=True
        print("Keep working")
    else:
        robot["is_running"]=False
        print("Go charging")
    print(robot)

    robot={
        "name":"Robot-01",
        "battery":80,
        "is_running":True
    }
    robot["speed"]=10
    print(robot)

    del robot["speed"]
    print(robot)
    robot["status"]="Working"
    print(robot)

    robot={
        "name":"Robot-01",
        "battery":80
    }

    robots=[
        {"name":"Robot-01","battery":80},
        {"name":"Robot-02","battery":15},
        {"name":"Robot-03","battery":60}
    ]
    for robot in robots:
        print(robot["name"])

    robot={
        "name":"Robot-01",
        "battery":80,
        "status":"Working"
    }
    print(robot["battery"])
    print(robot.keys())
    print(robot.values())

    car={
        "brand":"Toyota",
        "year":2025,
        "speed":120
    }
    print(car.keys())
    print(car.values())
    print(car.items())

    for key,value in car.items():
        print(key,value)

    robot={
        "name":"Robot-01",
        "battery":80,
        "status":"Working"
    }
    for key,value in robot.items():
        print(key,value)
        print(f"{key}={value}")

    name="andy"
    print(name.upper())

    name="ANDY"
    print(name.lower())

    message="Hello Python"
    print(message.upper())
    print(message.lower())
    print(message.replace("Python","Andy"))

    status="Robot is working"
    print(status.replace("working","charging"))

    message="Robot-01 is working"
    print(message.replace("working","charging"))

    message="Robot-01 battery low"
    words=message.split()
    print(words)

    message="Andy is learning Python"
    words=message.split()
    print(words)
    print(words[0])

    message="Robot battery is low"
    words=message.split()
    print(words[2],words[3])

    message="    Hello Andy  "
    clean_name=message.strip()
    print(clean_name)

    status="   Robot is working   "
    clean_status=status.strip()
    print(status)
    print(clean_status)

    names=["Andy","Tom","Jack"]
    if "Andy" in names:
        print("Found")

    message="Robot battery is low"
    if "battery" in message:
        print("Found battery")

    message="Robot tempurature is high"
    if "high" in message:
        print("Warning")
    else:
        print("Normal")

    name=input("What is your name?")
    print(f"Hello {name}")

    name=input("What is your robot name?")
    print(f"Robot name is {name}")

    name=input("What is your name?")
    city=input("What is your city?")
    print(f"Hello {name}, you live in {city}.")

    age=int(input("How old are you?"))
    print(age)
    if age>=18:
        print("Adult")
    else:
        print("Minor")

    temperature=float(input("Enter temperature"))
    if temperature>=40:
        print("Danger")
    else:
        print("Normal")

    try:
        age=int(input("Enter your age:"))
        print(age)
    except:
        print("please enter a number")

    while True:
        try:
            temperature=float(input("Enter temperature:"))
            break
        except:
            print("Please enter a number")
    if temperature>=40:
        print("Danger")
    elif temperature>=30:
        print("High")
    else:
        print("Normal")

    while True:
        password=input("Enter password:")
        if password=="1234":
            print("Access granted")
            break
        else:
            print("Access denied")


    def hello(name):
        print(f"Hello {name}")
    name="Andy"
    hello(name)

def greet(name):
    print(f"Hello,{name}!")
name="Andy"

def greet(name):
    print(f"Hello,{name}!")
greet("Andy")

def add(a,b):
    return a+b
result=add(10,20)
print(result)



