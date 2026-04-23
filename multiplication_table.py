while True:
    try:
        num = int(input("Enter a number: "))
        break
    except ValueError:
        print("Please enter a valid integer.")
 
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")