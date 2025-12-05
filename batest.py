from tkinter import *


def show_page(page):
    page.tkraise()


window = Tk()

#--------afbeeldingen---------
icon = PhotoImage(file='images.png')
kabouter = PhotoImage(file='images.png')

#-----basis window------
window.geometry("320x568")
window.title("BabbelApp")
window.iconphoto(True,icon)
window.config(background="#9DD9D9")


#=======================PAGINA'S============================


container = Frame(window)
container.pack(fill="both", expand=True)

#-----------login-page----------
page_login = Frame(container, bg="#9DD9D9")
page_login.place(relwidth=1, relheight=1)

#--------home_page------
page_main = Frame(container, bg="#9DD9D9")
page_main.place(relwidth=1, relheight=1)

#------------activiteiten pagina--------
page_acti = Frame(container, bg="#9DD9D9")
page_acti.place(relwidth=1, relheight=1)

#------------menu pagina--------
page_menu = Frame(container, bg="#9DD9D9")
page_menu.place(relwidth=1, relheight=1)

#-------------huisdier pagina------------
page_huisdier = Frame(container, bg="#9DD9D9")
page_huisdier.place(relwidth=1, relheight=1)


#=====================inhoud van LOGIN PAGINA===================


label = Label(page_login,
              text="BabbelApp",
              font=("arial",20,"bold"),
              fg="black",
              bg="#9DD9D9",)

gebruikersnaam = Entry(page_login)

wachtwoord = Entry(page_login, show='*')

inlogbutton = Button(page_login,
                    text="INLOGGEN",
                    bg='white',
                    fg='black',
                    command=lambda: show_page(page_main))


label.pack(pady=50)
gebruikersnaam.pack(pady=10)
wachtwoord.pack(pady=10)
inlogbutton.pack(pady=10)




#====================inhoud van HOMEPAGINA=========================


menubutton = Button(page_main,
                    text="MENU",
                    font=("Arial", 15),
                    command=lambda: show_page(page_menu))

welkomtekst = Label(page_main,
               text="Welkom in de BabbelApp",
               font=("Arial", 15),
               bg="#B4F8C8")

babbelknop = Button(page_main,
                    text="KLIK HIER\n OM TE \nBABBELEN",
                    font=("Arial", 30))


menubutton.place(x=0, y=0)
welkomtekst.pack(pady=50)
babbelknop.pack(pady=70)



#====================inhoud van ACTIVITEITEN PAGINA=========================


menubutton = Button(page_acti,
                    text="MENU",
                    font=("Arial", 15),
                    command=lambda: show_page(page_menu))

label2 = Label(page_acti,
               text="Activiteiten",
               font=("Arial", 15),
               bg="#B4F8C8")
add_button = Button(page_acti,
                    text="+ activiteit toevoegen",
                    font=("Arial", 15))


menubutton.place(x=0,y=0)
label2.pack(pady=50)
add_button.pack(pady=100)



#====================inhoud van MENU PAGINA=========================

acti_menu = Button(page_menu,
                    text="Activiteiten",
                    font=("Arial", 15),
                    command=lambda: show_page(page_acti))

home_menu = Button(page_menu,
                    text="Home",
                    font=("Arial", 15),
                    command=lambda: show_page(page_main))

huisdier_menu = Button(page_menu,
                        text="Mijn Huisdier",
                        font=("Arial", 15),
                        command=lambda: show_page(page_huisdier))

logout_button = Button(page_menu,
                    text="Uitloggen",
                    font=("Arial", 15),
                    command=lambda: show_page(page_login))


home_menu.pack(pady=10)
acti_menu.pack(pady=10)
huisdier_menu.pack(pady=10)
logout_button.pack(pady=150)


#===========================inhoud van HUISDIER PAGINA=====================

menubutton = Button(page_huisdier,
                    text="MENU",
                    font=("Arial", 15),
                    command=lambda: show_page(page_menu))

label3 = Label(page_huisdier,
               text="Mijn Huisdier",
               font=("Arial", 15),
               bg="#B4F8C8")


menubutton.place(x=0,y=0)
label3.pack(pady=50)



# start met login pagina
show_page(page_login)
window.mainloop()
