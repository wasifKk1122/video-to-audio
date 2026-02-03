from moviepy.editor import VideoFileClip
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# hide tkinter main window
Tk().withdraw()

vid = askopenfilename()
video = VideoFileClip(vid)

audio = video.audio
audio.write_audiofile("speak.mp3")

print("Successfully created audio file")
