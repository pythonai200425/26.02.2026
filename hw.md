# Homework – Hash, Equality, *args, **kwargs

Solve at least **one** question (recommended to try more)

Submit your solutions as **Python code**

## Question 1 – Same hash, constant equality (sets + dicts)

### Version A – `__eq__` always returns True

Read the following code carefully:

```python
class AlwaysEqual:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 999

    def __eq__(self, other):
        if not isinstance(other, AlwaysEqual):
            return False
        return True


obj_a = AlwaysEqual(10)
obj_b = AlwaysEqual(10)

s = set()
s.add(obj_a)
s.add(obj_b)

print("Set length:", len(s))


d = {}
d[obj_a] = "apple"
d[obj_b] = "banana"

print("Dict length:", len(d))
print("d[obj_a]:", d[obj_a])
```

### Questions (Version A):

1. How many items will the set contain?
2. Why?
3. How many items will the dict contain?
4. What will `d[obj_a]` return?
5. Did the second insert override the first value? Explain.

### Version B – `__eq__` always returns False

Now read this modified version:

```python
class NeverEqual:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 999

    def __eq__(self, other):
        if not isinstance(other, NeverEqual):
            return False
        return False


obj_a = NeverEqual(10)
obj_b = NeverEqual(10)

s = set()
s.add(obj_a)
s.add(obj_b)

print("Set length:", len(s))


d = {}
d[obj_a] = "cat"
d[obj_b] = "dog"

print("Dict length:", len(d))
print("d[obj_a]:", d[obj_a])
```

### Questions (Version B):

6. How many items will the set contain now?
7. Why?
8. How many items will the dict contain now?
9. What will `d[obj_a]` return now?
10. Explain the difference between Version A and Version B.

## Question 2 – *args: check duplicates

Write a function named `has_duplicates(*args)` that:

* gets any amount of values
* returns `True` if **any value appears at least twice**
* otherwise returns `False`

Rules:

* Don’t print inside the function (return only)
* Values can be ints, strings, floats, booleans

### Demo (example usage)

```python
print(has_duplicates(1, 2, 3))
# expected: False

print(has_duplicates(1, 2, 2, 3))
# expected: True

print(has_duplicates("a", "b", "a"))
# expected: True
```

Bonus (optional):

* Add another function `find_duplicates(*args)` that returns a `set` of duplicated values

## Question 3 – **kwargs: easy filter

Write a function named `pick_keys(**kwargs)` that:

* receives any keyword arguments
* returns a **new dict** that contains **only** the keys that start with the prefix `"is_"`

Rules:

* Don’t change the original `kwargs`
* Return a new dict

### Demo (example usage)

```python
result = pick_keys(name="Dana", is_admin=True, age=20, is_active=False)
print(result)
# expected:
# {'is_admin': True, 'is_active': False}
```

Bonus (optional):

* Add a parameter `prefix="is_"` so the user can choose a different prefix

Good luck 🚀

Submit email: **[pythonai200425+advance1@gmail.com](mailto:pythonai200425+advance1@gmail.com)**
