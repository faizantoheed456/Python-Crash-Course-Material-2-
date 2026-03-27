#Ask user to input a number then check whether the number is multiple of 5
number_prompt = input('Enter a number : ')
number_prompt = int(number_prompt)

if number_prompt % 5 == 0:
    print(f"{number_prompt} is the multiple of 5.")
else:
    print(f"{number_prompt} is not the multiple of 5.")