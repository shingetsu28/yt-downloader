import tkinter
import customtkinter
import yt_dlp

# options for yt_dlp, best is both video and audio merged together
# there are many more options present in the yt_dlp documentation
yt_opts ={'format' : 'best'}

#download function
def startDownload():
    with yt_dlp.YoutubeDL(yt_opts) as ydl:
        ydl.download(url_var.get())


#settings
customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("green")

#frame
app = customtkinter.CTk()
app.geometry("720x480")
app.title("Youtube Video Downloader")

#add ui elements
title = customtkinter.CTkLabel(app, text="Insert Youtube Video URL")
title.pack(padx=10, pady=10)

#link
url_var = tkinter.StringVar()
link = customtkinter.CTkEntry(app, width=350, height=40, textvariable=url_var)
link.pack()

#download button
download1 = customtkinter.CTkButton(app, text="Download in 720p", command = startDownload)
download1.pack(padx=10, pady=10)

#run
app.mainloop()