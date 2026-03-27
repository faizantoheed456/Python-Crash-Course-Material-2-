#Ask the user about how many people are attending the dinner. If peoples are more than 8 they'll
#wait for table otherwise table is ready

dining_people = input('How many people are there in dinner group? ')
dining_people = int(dining_people)

if dining_people > 8:
    print("\nYou will have to wait for dining table")
else:
    print("\nYour table is ready for dinner.")