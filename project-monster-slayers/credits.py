#Joshua Chan

#All the imported modules are used for the GUI and sound effects of the credit screen
import tkinter as tk
from tkinter import PhotoImage
import pygame
from playsound3 import playsound
#Functions
#Sound Functions
def play_adler_message():
    playsound("./assets/fart-no-bark.mp3")
    #Add whatever sound you want to play for your msg
def play_joshua_message():
    playsound("./assets/bark-fart-sound.mp3")
def play_oliver_message():
    playsound("./assets/discord-cat-scream.mp3")

#Button Functions
def back_button():
    credit.destroy()
    import menuScreen
    #Sends you back to the menu screen
def sources_button():
    #Closes the credit screen
    credit.destroy()

    #Source Screen Setup
    sources = tk.Tk()
    sources.geometry("1280x720")
    sources.config(bg="black")
    sources.title("Sources")

    #Functions
    def back_button_sources():
        sources.destroy()
        Credit_Screen()

    #Labels
    Sources_Label= tk.Label(sources, text= "Sources:" +
                            "\n"+"https://www.myinstants.com/en/instant/dog-bark-fart-17996/"+ 
                            "\n"+"https://www.myinstants.com/en/instant/fart-no-bark-83517/"+
                            "\n"+"https://www.myinstants.com/en/instant/discord-cat-scream-35076/"+
                            "\n"+"https://tenor.com/view/gog-alien-dog-gog-alien-alien-dog-gif-9397488283710425951"+
                            "\n"+"Game sounds are made by Adler",
                            font=("Arial",20), 
                            fg="yellow",
                            bg ="black")
    Sources_Label.place(x=640,y=100, anchor = "center")

    #Buttons
    Source_Back_Button= tk.Button(sources,text = "  Back  ", font=("Arial", 25), fg="black", bg= "gray", command= back_button_sources)
    Source_Back_Button.place(x=640,y=600,anchor="center")



    sources.mainloop()

#Main Credit Screen
def Credit_Screen():
    #Credit Screen Setup
    global credit
    credit = tk.Tk()
    credit.geometry("1280x720")
    credit.config(bg="black")
    credit.title("Credit Screen")

    #Images
    Adler_Img= PhotoImage(file="./assets/Adler.png")
    Joshua_Img= PhotoImage(file="./assets/Joshua.png") 
    Oliver_Img=PhotoImage(file="./assets/Oliver.png")

    Adler_Img=Adler_Img.subsample(4,4)
    Joshua_Img=Joshua_Img.subsample(1,1)
    Oliver_Img=Oliver_Img.subsample(1,1)

    Adler_Image= tk.Label(credit, image= Adler_Img)
    Joshua_Image= tk.Label(credit, image= Joshua_Img)
    Oliver_Image= tk.Label(credit, image= Oliver_Img)
    #Image Placement
    Adler_Image.place(x=250,y=250,anchor="center")
    Joshua_Image.place(x=680,y=200,anchor="center")
    Oliver_Image.place(x=1100,y=225,anchor="center")

    #Labels
    Credit_Label= tk.Label(credit, text= "Credits",font=("Arial",40), fg="yellow",bg ="black")

    Adler_Label= tk.Label(credit,text="Adler"+
                          "\n"+"Main Game+code"+
                          "\n"+"Merged the code"+
                          "\n"+"Personally made game sounds+code"
                          ,font=("Arial",15),fg="black",bg="gray")
    Joshua_Label= tk.Label(credit,text="Joshua"+
                           "\n"+"Credit&Source Screen+code, "+
                           "\n"+"Menu Screen+code, "+
                           "\n" + "Win Screen+code"
                           ,font=("Arial",15),fg="black",bg="gray")
    Oliver_Label= tk.Label(credit,text="Oliver"+
                           "\n"+"Win screen_V3+code"+
                           "\n"+"Project Management/Documentation"+
                           "\n"+"Card ideas & implementation"+
                           "\n"+"github repository+management"
                           ,font=("Arial",15),fg="black",bg="gray")
    #Label Placement
    Adler_Label.place(x=250,y=410,anchor="center")
    Joshua_Label.place(x=680,y=418,anchor="center")
    Oliver_Label.place(x=1100,y=410,anchor="center")
    Credit_Label.place(x=190,y=50, anchor = "center")

    #Buttons
    Adler_Button= tk.Button(credit,text="Message", font=("Arial",20),fg="black",bg="yellow", command=play_adler_message)
    Joshua_Button= tk.Button(credit,text="Message", font=("Arial",20),fg="black",bg="yellow", command=play_joshua_message)
    Oliver_Button= tk.Button(credit,text="Message", font=("Arial",20),fg="black",bg="yellow", command=play_oliver_message)
    Back_Button= tk.Button(credit,text = "    Back    ", font=("Arial", 15), fg="black", bg= "gray", command= back_button)
    Sources_Button= tk.Button(credit,text="  Sources  ", font=("Arial", 15), fg="black", bg= "yellow", command= sources_button)
    #Button Placement
    Adler_Button.place(x=200,y=650)
    Joshua_Button.place(x=590,y=650)
    Oliver_Button.place(x=1020,y=650)
    Back_Button.place(x=1220,y=655,anchor="center")
    Sources_Button.place(x=1220,y=695,anchor="center")

    credit.mainloop()

#Calls the credit screen function to open the credit screen
Credit_Screen()