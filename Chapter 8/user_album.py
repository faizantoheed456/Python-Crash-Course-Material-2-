#Make a function make_album that builds a dictionary should takes three parameters: artist name,
#album title , and a default parameter no of songs with none value. Use a while loop to take
#user input and then call a function dont forget to add quit logic

def make_album(artist_name , album_title , no_of_songs=None):
    """Formatting an artist dictionary"""
    if no_of_songs:
        artist_info = {
            'artist_name': artist_name.title(),
            'album_title': album_title.title(),
            'no_of_songs': no_of_songs,
        }
        return artist_info
    else:
        artist_info = {
            'artist_name': artist_name.title(),
            'album_title': album_title.title(),
        }
        return artist_info
    
while True:
    a_name = input("\nEnter an artist name : ")
    if a_name == 'q':
            break
    a_title = input("\nEnter an artist album title : ")
    if a_title == 'q':
            break
    prompt = input('Do you want to enter no of songs of your favourite artist? (yes/no) ')
    if prompt == 'yes':
        a_songs = input("Enter no of songs of artist name : ")
        if a_songs == 'q':
            break
        a = make_album(a_name, a_title, a_songs)
        print(a)
    else:
        b = make_album(a_name, a_title)
        print(b)