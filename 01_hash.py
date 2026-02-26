class A:
    def __hash__(self):
        return 42

    def __eq__(self, other):
        return True

a1 = A()
a2 = A()

d = {}
d[a1] = "first"
d[a2] = "second"  # a1 == a2 ? False

d3 = {a1, a2}
print(d3)

# print(len(d))
# print(d)
print(d[a1])

d1 = {1: 'hi'}
d1[1] = 'bye'

x = 1
y = 1
d1[x] = 'hi'
d1[y] = 'bye'  # y hashcode 1 x == y True
print(d1[x])

d[a1] = "first"
d[a1] = "second"