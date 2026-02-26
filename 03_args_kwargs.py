from abc import abstractmethod

def add_numbers(*args):
    return sum(args)

print(add_numbers(1, 3, 4))
t1 = (1, 3, 4)
print(sum(t1))
print(max(1, 6, 7, -22))

def multiply_all(*args):
    if not args:  # same as len(args) == 0
        return 0
    result = 1
    for num in args:
        result *= num
    return result


print(multiply_all())  # 0
print(multiply_all(1))  # 1
print(multiply_all(2, 7))  # 14

def print_info(**kwargs):
    print(kwargs)
    print(type(kwargs))

print_info(name='Alice', age=27, height=1.7)
#                to:
# {'name':'Alice', 'age':27, 'height':1.7}

def both(*args, **kwargs):
    print(args, kwargs)

both(1, 3, 4, name='roni', height=1.99)

class Car:
    def __init__(self, **kwargs):
        self.brand = kwargs.get("brand")
        self.year = kwargs.get("year")
        self.color = kwargs.get("color")

car = Car(brand="Toyota", year=2020, color="Black")
print(car.brand)

def log_event(level, *messages):
    prefix = f"[{level.upper()}]"
    # args is a tuple, so we can join it easily
    full_message = " - ".join(str(msg) for msg in messages)
    print(f"{prefix} {full_message}")

log_event("info", "User logged in", "IP: 192.168.1.1", "Session: A123")

def create_user(username, **user_data):
    user_profile = {
        "username": username,
        "active": True,
        "details": user_data  # metadata is a dictionary
    }
    return user_profile

# Users can add any extra info they want
user1 = create_user("dev_pro", email="dev@example.com", role="admin")
user2 = create_user("guest_99", country="UK", age=25)
