import tkinter as tk
import time
import pyautogui as pya
import os, sys
import winsound
from PIL import Image, ImageTk




dir = os.path.dirname(os.path.abspath(sys.argv[0]))
time.sleep(2)
ISRUN=False
pya.hotkey("win", "d")
time.sleep(1)
im=pya.screenshot('desktop.png')
root=tk.Tk()
time.sleep(1)
root.geometry("{}x{}+0+0".format(root.winfo_screenwidth(),root.winfo_screenheight()))
bg= tk.PhotoImage(file="desktop.png")
time.sleep(1)
bgimage=tk.Label(root,image=bg,width=root.winfo_screenwidth(),height=root.winfo_screenheight(),borderwidth=0)
bgimage.place(x=0,y=0)
root.attributes("-fullscreen",True)
root.attributes("-topmost",True)
def updateIMG(number, sleepNUM):
    imgName =dir+"/bsod"+str(number)+".png"
    img = Image.open(imgName).resize((root.winfo_screenwidth(),root.winfo_screenheight()), Image.LANCZOS)
    bg1 = ImageTk.PhotoImage(img)
    bgimage.configure(image = bg1, cursor='none')
    bgimage.image = bg1
    root.update()
    time.sleep(sleepNUM)
def iniate(event):
    global ISRUN
    if ISRUN==False:
        ISRUN=True
        time.sleep(1)
        updateIMG(1, 6)
        winsound.PlaySound(dir + '/hallway-ambiance-extended-five-nights-at-freddys-2-music.wav', winsound.SND_ASYNC)
        updateIMG(8, 0.3)

        updateIMG(1, 3)
        updateIMG(2, 7)
        updateIMG(3, 2)
        winsound.PlaySound(dir + '/hallway-ambiance-extended-five-nights-at-freddys-2-music.wav', winsound.SND_ASYNC)
        updateIMG(9, 0.3)

        updateIMG(3, 5)
        updateIMG(4, 3)
        updateIMG(5, 4)
        winsound.PlaySound(dir + '/erro.wav', winsound.SND_ASYNC)
        updateIMG(6, 4)

        winsound.PlaySound(dir + '/five-nights-at-freddys-full-scream-sound_2 (1).wav', winsound.SND_ASYNC)

        updateIMG(10, 1)

bgimage.bind('<Button-1>', iniate)
root.mainloop()