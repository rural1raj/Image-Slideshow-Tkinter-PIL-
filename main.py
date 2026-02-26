import tkinter as tk 
import time as tm
from PIL import Image,ImageTk


root= tk.Tk()
root.geometry('900x600')
root.title('Image slideshow')

titel_label=tk.Label(
    root,
    text="Saumya Singh Image Slideshow",
    font=('Helvetica',10,'bold'),
    background="green",
    foreground='pink',
    pady=10,
)
titel_label.pack(fill="x")

imaage_path= [
    r"C:\Users\LENOVO\Pictures\pachan task 3\task4\Happy Saraswati Puja story1.png",
   ]

image_size=(500,600)
images=[]

for path in imaage_path:
    img= Image.open(path)
    img= img.resize(image_size)
    images.append(img)

photo_image= []

for img in images:
    photo= ImageTk.PhotoImage(img)
    photo_image.append(photo)

image_label= tk.Label(root)
image_label.pack(pady=20)


def start_slideshow():
    image_label.config(image=photo)
    image_label.image= photo
    root.update()
    tm.sleep(2)

paly_butten= tk.Button(
    root,
    text="Play Slide",
    font=('calebri',10,"bold"),
    background="red",
    foreground="green",
    command= start_slideshow(),
)

paly_butten.pack(pady=10,)


root.mainloop()
