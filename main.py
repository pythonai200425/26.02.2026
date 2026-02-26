
class A:
    pass
a_obj = A()
b_obj = A()
print(a_obj)
d3 = {a_obj: 'hello', b_obj:'bye'}
print(d3[a_obj])
print(d3[b_obj])

# '<__main__.A object at '
#
print(a_obj.__hash__())
print(hex(a_obj.__hash__()).upper())
b = 30000000
print(b.__hash__())
# hashing

# dict: {key: value}
d = {'danny': 90, 'shlomo': 80}
print(d['danny'])

# set
a = {'aa', 'a', '0', 12}
a.add('aa')
a[0]
# 300 in [6, 9, -1, 9, 0, 6, 300]  -> 6 oper
# 300 in {6, 9, -1, 0, 6, 300}  -> 1 oper
d1 =  {300: 'hi'}
d2= {300: 300}
print(d2[300])