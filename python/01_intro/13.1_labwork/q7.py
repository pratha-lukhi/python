arr = [10, 20, 30, 40, 50]

search = int(input("Enter element to search: "))

if search in arr:
    print("Element found at index:", arr.index(search))
else:
    print("Element not found")

    