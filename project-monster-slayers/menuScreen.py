#Joshua Chan
import tkinter as tk

def menu_screen():
    def doPlay():
        Menu.destroy()
        import main

    def doCredits():
        Menu.destroy()
        import credits
    #Menu Setup
    global Menu
    Menu = tk.Tk()
    Menu.geometry("1280x720")
    Menu.config(bg="black")
    Menu.title("Menu Screen")
    background_image = tk.PhotoImage(file="assets/Monster Menu Screen.png")
    #Labels
    background_Label = tk.Label(Menu, image=background_image)
    title_Label = tk.Label(Menu, text="Monster Slayers",font=("Impact",60), fg="yellow", bg="green")

    background_Label.place(x=0, y=0, relwidth=1, relheight=1)
    title_Label.place(x=640, y=365, anchor="center")

    #Button
    Play_Button= tk.Button(Menu, text="     Play     ", font=("Arial",30), fg="black",bg="red", command=doPlay)
    Credits_Button= tk.Button(Menu, text="Credits", font=("Arial",30), fg="dark gray",bg="gray",command=doCredits)
    Play_Button.place(x=640,y=685,anchor="center")
    Credits_Button.place(x=1190,y=45,anchor="center")

    Menu.mainloop()
menu_screen()
