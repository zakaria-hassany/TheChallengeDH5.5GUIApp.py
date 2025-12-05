from tkinter import *

window = Tk()

#--------afbeeldingen---------

icon = PhotoImage(file='images.png')
kabouter = PhotoImage(file='images.png')


#-----basis window------

window.geometry("320x568")
window.title("BabbelApp")
window.iconphoto(True,icon)
window.config(background="#9DD9D9")

#------welkom tekst--------

label = Label(window,
text="Welkom in de BabbelApp",
font=("arial",13,"bold"),
fg="black",
bg="#9DD9D9",
image=kabouter,
compound ='top')

label.pack()
#label.place(x=70, y=30)

#------gebruikersnaam-------
gebruikersnaam = Entry()
gebruikersnaam.pack()

#------wachtwoord------
wachtwoord = Entry()
wachtwoord.pack()
wachtwoord.config(show='*')

#------login knop--------

babbelknop = Button(window,text="INLOGGEN",bg='white',fg='grey')
babbelknop.pack()
# button.config(command= <functie>)

#-----run------
window.mainloop()
