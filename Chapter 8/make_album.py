#Make a function make_album that builds a dictionary should takes three parameters: artist name,
#album title , and a default parameter no of songs with none value. call function three times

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
    
album_1 = make_album('Atif Aslam' , 'yaad' , 43)
print(album_1)
album_2 = make_album('Ali zafar' , 'aahat')
print(album_2)
album_3 = make_album('Sajad ali' , 'ravi')
print(album_3)