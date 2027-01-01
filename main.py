import json
import random
def search_song(songs,search,field):
    search = search.strip().lower()
    for index, song in enumerate(songs):
        if search in song[field].lower():   # partial match works too
            return index
    return None

def next_song(songs, current_index,queue,shuffle,repeat):
    if queue:
        song = queue.pop(0)
        current_index=songs.index(song)
        return current_index
    if repeat=="one":
        return current_index
    if shuffle:
        index = random.randint(0,len(songs)-1)
        if len(songs)>1:
            while index == current_index:
                index=random.randint(0,len(songs)-1)
        return index
    if current_index < len(songs) - 1:
        return current_index + 1
    if repeat=="all":
        return 0 
    print("This is the last song.")
    return current_index
def previous_song(songs, current_index):
    if current_index > 0:
        return current_index - 1
    print("This is the first song.")
    return current_index

def display_song(songs, current_index):
    song = songs[current_index]
    minutes, seconds = divmod(song["duration"], 60)
    print("Name:", song["name"])
    print("Artist:", song["artist"])
    print("Album:", song["album"])
    print(f"Duration: {minutes}:{seconds:02d}")
    print("Plays:",song.get("plays", 0))
def add_song(songs):
    name = input("Song name: ").strip()
    artist = input("Artist: ").strip()
    album = input("Album: ").strip()

    if not name or not artist:
        print("Name and artist can't be empty.")
        return

    try:
        duration = int(input("Duration in seconds: "))
        if duration <= 0:
            raise ValueError
    except ValueError:
        print("Duration must be a positive whole number.")
        return

    songs.append({
        "name": name,
        "artist": artist,
        "album": album,
        "duration": duration,
        "liked": False,
        "plays":0
    })
    save_songs(songs)
    print(f"'{name}' added!")
def save_songs(songs):
    with open("songs.json","w") as songs_file:
        json.dump(songs,songs_file,indent=4)
def load_songs():
    try:
        with open("songs.json","r") as songs_file:
            return json.load(songs_file)
    except(FileNotFoundError,json.JSONDecodeError):
        return [
    {"name": "Blinding Lights", "artist": "The Weeknd", "album": "After Hours", "duration": 200},
    {"name": "Yellow", "artist": "Coldplay", "album": "Parachutes", "duration": 266},
]
def toggle_like(songs, current_index):
    song=songs[current_index]
    song["liked"] = not song.get("liked",False)#set song[liked] equal to opposite of its current value so we can like unlike it 
    save_songs(songs)
    if song["liked"]:
        print("liked",song["name"])
    else:
        print("unliked",song["name"])
def show_liked(songs):
    count=0
    for song in songs:
        if song.get("liked",False)==True: #The False here doesn't mean "set it to false." It means "if the key is missing, use False instead of crashing.
            print(song["name"],song["artist"])
            count+=1
    if count==0:
        print("no liked songs yet")        
def add_to_recent(recent,song):
    if song in recent:
        recent.remove(song)
    recent.insert(0,song)
    if len(recent)>5:
        recent.pop()
def show_recent(recent):
    if not recent:
        print("No recently played songs yet")
        return
    for number, song in enumerate(recent,1):    
        print(number,song["name"],song["artist"])
def save_playlists(playlists):
    with open("playlists.json","w") as playlists_file:
        json.dump(playlists,playlists_file,indent=4)
def load_playlists():
    try:
        with open("playlists.json","r") as playlists_file:
            return json.load(playlists_file)
    except(FileNotFoundError,json.JSONDecodeError):
        return {}
def create_playlist(playlists):
    name = input("playlist name: ").strip()
    if not name:
        print("name is needed ")
        return
    if name in playlists:
        print("name already in use")
        return
    playlists[name]=[]
    save_playlists(playlists)
    print("playlist created ")
def add_to_playlist(playlists,songs,current_index):
    if not playlists:
        print("make a playlist first")
        return
    for name in playlists:
        print (name)
    choice_name=input("Enter the name of the playlist: ").strip()
    if choice_name not in playlists:
        print("No playlist exists with this name")
        return
    song_name = songs[current_index]["name"]
    if song_name in playlists[choice_name]:
        print("song is already present")
        return
    playlists[choice_name].append (song_name)
    save_playlists(playlists)
    print("song added to playlist")
def show_playlist(playlists):
    if not playlists:
        print("No playlists yet .Create one first")
        return
    for name in playlists:
        print(name)
    choice_name=input("Enter the name of the playlist: ").strip()
    if choice_name not in playlists:
        print("No such playlist exists")
        return
    if not playlists[choice_name]:
        print("The playlist is empty")
        return
    for number ,song_name in enumerate(playlists[choice_name],1):
        print (number,song_name)
def delete_playlist(playlists):
    if not playlists:
        print("No playlists yet. Create one first")
        return
    for name in playlists:
        print(name)
    choice_name=input("Enter the name of the playlist: ").strip()
    if choice_name not in playlists:
        print("No such playlist exists")
        return
    choice= input("Are you sure?").strip().lower()
    if (choice in {"y","yes"}):
        del playlists[choice_name]
        save_playlists(playlists)
        print("Playlist has been deleted")
def add_to_queue(queue,songs,current_index):
    song=songs[current_index]
    queue.append(song)
    print(f"{song['name']} added!.Songs waiting:{len(queue)}")
def show_queue(queue):
    if not queue:
        print("queue is empty")
        return
    for number,song in enumerate(queue,1):
        print(number,song["name"],song["artist"])
def toggle_shuffle(shuffle):
    shuffle = not shuffle
    if shuffle:
        print("shuffle is On")
    else:
        print("shuffle is OFF")
    return shuffle
def cycle_repeat(repeat):
    if repeat == "off":
        repeat = "all"
        print("Repeat is for all")
    elif repeat=="all":
        repeat="one"
        print("Repeat is for one")
    else:
        repeat="off"
        print("Repeat is off")
    return repeat
def search_menu(songs,current_index):
    print("1. Name")
    print("2. Artist")
    print("3. Album")
    field_choice= input("search by : ").strip()
    if field_choice == "1":
        field = "name"
    elif field_choice == "2":
        field = "artist"
    elif field_choice == "3":
        field = "album"
    else:
        print("Invalid choice")
        return current_index
    query = input ("Enter text to search : ")
    result = search_song(songs,query,field)
    if result is None : 
        print("song not found ")
        return current_index
    return result 
def show_sorted(songs):
    print("1. Name")
    print("2. Artist")
    print("3. Duration")
    sort_choice = input("Sort by: ").strip()
    if sort_choice == "1":
        field = "name"
    elif sort_choice == "2":
        field = "artist"
    elif sort_choice == "3":
        field = "duration"
    else:
        print("Invalid choice")
        return
    if field == "duration":
        sorted_songs = sorted(songs, key=lambda song: song[field])
    else:
        sorted_songs = sorted(songs, key=lambda song: song[field].lower())
    for number, song in enumerate(sorted_songs, 1):
        print(number, song["name"], song["artist"], song["duration"])
def record_play(songs,current_index):
    song=songs[current_index]
    song["plays"]=song.get("plays",0)+1
    save_songs(songs)
def show_most_played(songs):
    songs_sorted=sorted(songs,key = lambda song:song.get("plays",0),reverse=True)
    top_songs=songs_sorted[:5]
    for number,song in enumerate(top_songs,1):
        print(number,song["name"],song["artist"],song.get("plays",0))

songs=load_songs()
playlists=load_playlists()
current_index = 0
recent=[]
queue=[] 
shuffle = False 
repeat = "off"
add_to_recent(recent, songs[current_index])
record_play(songs,current_index)
while True:
    print("\n===== MY SPOTIFY =====")
    print("1. Display current song")
    print("2. Next song")
    print("3. Previous song")
    print("4. Search song")
    print("5. Add song")
    print("6. Like/Unlike current song")
    print("7. show liked songs ")
    print("8. Recently played")
    print("9. create a playlist")
    print("10. Add current song to playlist")
    print("11. View playlist")
    print("12. Delete playlist")
    print("13. Add song to queue")
    print("14. Show queue")
    print("15. Toggle shuffle")
    print("16. Toggle repeat")
    print("17. show sorted songs ")
    print("18. Most played songs")
    print("19. Exit")


    choice = input("Enter your choice: ").strip()

    if choice == "1":
        display_song(songs, current_index)
    elif choice == "2":
        current_index = next_song(songs, current_index,queue,shuffle,repeat)
        add_to_recent(recent,songs[current_index])
        record_play(songs,current_index)
        display_song(songs, current_index)
    
    elif choice == "3":
        current_index = previous_song(songs, current_index)
        add_to_recent(recent,songs[current_index])
        record_play(songs,current_index)
        display_song(songs, current_index)

    elif choice == "4":
        current_index = search_menu(songs, current_index)
        add_to_recent(recent, songs[current_index])
        record_play(songs,current_index)
        display_song(songs, current_index)
    elif choice == "5":
        add_song(songs)
    elif choice == "6":
        toggle_like(songs,current_index)
    elif choice == "7":
        show_liked(songs)
    elif choice == "8":
        show_recent(recent)
    elif choice == "9":
        create_playlist(playlists)
    elif choice == "10":
        add_to_playlist(playlists,songs,current_index)
    elif choice == "11":
        show_playlist(playlists)
    elif choice == "12":
        delete_playlist(playlists)
    elif choice == "13":
        add_to_queue(queue,songs,current_index)
    elif choice == "14":
        show_queue(queue)
    elif choice == "15":
        shuffle = toggle_shuffle(shuffle)
    elif choice == "16":
        repeat = cycle_repeat(repeat)
    elif choice == "17":
        show_sorted(songs)
    elif choice == "18":
        show_most_played(songs)
    elif choice == "19":
        print("Goodbye!")
        break
    else:
        print("invalid choice ,try again")
        