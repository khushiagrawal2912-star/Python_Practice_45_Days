# __len__() 
# create a playlist class:

class Playlist:
    def __init__(self,songs):
        self.songs = songs
    def __len__(self):
        return len(self.songs)
ply = Playlist(["Barsaat","Taare","Hanuman chalisha"])
print(len(ply))
