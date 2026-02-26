

class Balance:
    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def __hash__(self):
        # return self.account_number
        return hash((self.account_number, self.name, self.balance))

    def __eq__(self, other):
        if isinstance(other, int):
            return False
        return self.balance == other.balance

class A:
    def __init__(self):
        pass

    # def __hash__(self):
    #     return 42

# a1 = A()
# a2 = A()
#
# d = {}
# d[a1] = "first"
# d[a2] = "second"  # a1 == a2 ? False

b1 = Balance(1, 'danny', 200)
b2 = Balance(2, 'sharon', 200)
b3 = Balance(2, 'sharon', 200)
print(b1 == b2)

print(b1 == 1)
d1 = {b1: 'danny', 1:'sharon'}
print(d1)