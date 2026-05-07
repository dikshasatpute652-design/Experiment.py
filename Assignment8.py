d = {"a": 50, "b": 20, "c": 40}
print("Ascending:", dict(sorted(d.items(), key=lambda x: x[1])))
print("Descending:", dict(sorted(d.items(), key=lambda x: x[1], reverse=True)))

d = {"a": 10, "b": 20, "c": 30}
key = input("Enter key: ")
if key in d:
    print("Key exists")
else:
    print("Key does not exist")

    d1 = {"a": 10, "b": 20}
d2 = {"c": 30, "d": 40}
d1.update(d2)
print("Merged Dictionary:", d1)

t = (10, 20, 30)
t = t + (40,)
print(t)

t = (10, "Hello", 3.14, True)
print(t)

l = [10, 20, 30, 40]
print("Sum:", sum(l))

l = [10, 50, 30, 20]
print("Largest:", max(l))

s = {"apple", "banana"}

# add single item
s.add("cherry")
# add multiple items
s.update(["mango", "orange"])
print(s)

arr = [10, 20, 30, 40]
arr.reverse()
print(arr)

arr = [10, 20, 30, 40, 50]
# Display full array
print("Array:", arr)
# Access elements using index
print(arr[0])
print(arr[1])
print(arr[2])
print(arr[3])
print(arr[4])
