import os
import tkinter as tk
from tkinter import messagebox, END


#  Playlist Class

class Playlist:
    def __init__(self, name, songs):
        self.name = name.strip()
        self.songs = [s.strip() for s in songs if s.strip()]

    def save_to_file(self):
        if not self.name:
            raise ValueError("Playlist name cannot be empty.")
        if not self.songs:
            raise ValueError("Song list cannot be empty.")

        # Create directory if not exists
        if not os.path.exists("playlists"):
            os.makedirs("playlists")

        file_path = os.path.join("playlists", f"playlist_{self.name}.txt")

        # Prevent duplicate playlist names
        if os.path.exists(file_path):
            raise FileExistsError("Playlist with this name already exists.")

        with open(file_path, "w") as f:
            for song in self.songs:
                f.write(song + "\n")



# GUI APP CLASS

class MusicBoxApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MusicBox - Playlist Manager")
        self.root.geometry("700x450")

        
        # Widgets for Creating Playlist
        
        tk.Label(root, text="Playlist Name:", font=("Arial", 12)).place(x=20, y=20)
        self.playlist_name_entry = tk.Entry(root, width=30, font=("Arial", 12))
        self.playlist_name_entry.place(x=150, y=20)

        tk.Label(root, text="Enter Songs (one per line):", font=("Arial", 12)).place(x=20, y=60)
        self.song_text = tk.Text(root, width=40, height=10, font=("Arial", 12))
        self.song_text.place(x=20, y=90)

        self.save_button = tk.Button(root, text="Save Playlist", font=("Arial", 12),
                                     command=self.save_playlist)
        self.save_button.place(x=150, y=280)

        
        # Widgets for Viewing Playlists
    
        tk.Label(root, text="Existing Playlists:", font=("Arial", 12)).place(x=450, y=20)

        self.playlist_listbox = tk.Listbox(root, width=30, height=10, font=("Arial", 12))
        self.playlist_listbox.place(x=430, y=50)
        self.playlist_listbox.bind("<<ListboxSelect>>", self.display_playlist_songs)

        tk.Label(root, text="Playlist Songs:", font=("Arial", 12)).place(x=450, y=250)
        self.playlist_songs_label = tk.Label(root, text="", justify="left", font=("Arial", 11))
        self.playlist_songs_label.place(x=430, y=280)

        # Load playlists when app starts
        self.load_playlists()


    # Save Playlist Function

    def save_playlist(self):
        name = self.playlist_name_entry.get()
        songs = self.song_text.get("1.0", END).split("\n")

        try:
            playlist = Playlist(name, songs)
            playlist.save_to_file()
            messagebox.showinfo("Success", "Playlist saved successfully!")

            # Clear fields
            self.playlist_name_entry.delete(0, END)
            self.song_text.delete("1.0", END)

            # Refresh playlist list
            self.load_playlists()

        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except FileExistsError as e:
            messagebox.showerror("Duplicate", str(e))
        except Exception as e:
            messagebox.showerror("Error", "Something went wrong: " + str(e))

    
    # Load All Playlists
    
    def load_playlists(self):
        self.playlist_listbox.delete(0, END)

        if not os.path.exists("playlists"):
            return

        for file in os.listdir("playlists"):
            if file.endswith(".txt"):
                self.playlist_listbox.insert(END, file)

    
    # Display Songs Inside Playlist
    
    def display_playlist_songs(self, event):
        selection = self.playlist_listbox.curselection()
        if not selection:
            return

        file_name = self.playlist_listbox.get(selection[0])
        file_path = os.path.join("playlists", file_name)

        try:
            with open(file_path, "r") as f:
                songs = f.read()
            self.playlist_songs_label.config(text=songs)

        except FileNotFoundError:
            messagebox.showerror("Error", "Playlist file not found!")

        except Exception as e:
            messagebox.showerror("Error", str(e))



# Run the App

if __name__ == "__main__":
    root = tk.Tk()
    app = MusicBoxApp(root)
    root.mainloop()
