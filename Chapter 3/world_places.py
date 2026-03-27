#Make a list of atleast 5 places, print the original list, sort it temporarily and print it ,print the original
# list, sort in temporarily(reverse order) and print it,print the original list, reverse the list and print it, 
# reverse again and print it , sort it permanently and print it and  sort it permanently(reverse order) and print it 

fav_places = ['rome' , 'paris' , 'skardu' , 'moscow' , 'italy']

print(fav_places) #['rome' , 'paris' , 'skardu' , 'moscow' , 'italy']

#Temporary sorting
print(sorted(fav_places)) #[italy,moscow,paris,rome,skardu]

#original list
print(fav_places) #['rome' , 'paris' , 'skardu' , 'moscow' , 'italy']

#Temporary sorting(reverse order)
print(sorted(fav_places , reverse=True)) #[skardu,rome,paris,moscow,italy]

#original list
print(fav_places) #['rome' , 'paris' , 'skardu' , 'moscow' , 'italy']

#Reverse list
fav_places.reverse() #[italy,moscow,skardu,paris,rome]
print(fav_places) 

#Reverse list
fav_places.reverse() #[['rome' , 'paris' , 'skardu' , 'moscow' , 'italy']]
print(fav_places)

#Permanent sorting
fav_places.sort() ##[italy,moscow,paris,rome,skardu]
print(fav_places)

#Permanent sorting
fav_places.sort(reverse=True) #[skardu,rome,paris,moscow,italy]
print(fav_places)
print("Length of final list : ")
print(len(fav_places)) 