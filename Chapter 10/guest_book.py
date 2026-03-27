#Write a while loop that prompt user for their name. When they enter a name print a greeting
#message to a screen and add a line recording their visit in a file called guest_book.txt
filename = 'guest_book.txt'

print("Enter 'quit' when you're finished.\n")

while True:
    name = input("Please enter your name: ")
    
    if name.lower() == 'quit':
        break
    
    print(f"Hello, {name}! Welcome to our establishment.")
    
    with open(filename, 'a') as file_object:
        file_object.write(f"{name}\n")

print("\nThank you to all our guests! The guest book has been updated.")