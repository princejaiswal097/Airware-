import customtkinter as ctk
from PIL import Image
from Backend.air_qual import *

root=ctk.CTk()
root.title("Air-Ware")
root.geometry("500x720")
root.resizable(False,False)
root._set_appearance_mode("light")
root.iconbitmap("cloud-logo-vector.ico")

BGCOLOR = "#4A9FFF"
HEADER_SIZE = 45
frame1=ctk.CTkFrame(root,height=720,width=500,fg_color=BGCOLOR,corner_radius=0)
frame1.place(x=0,y=0)

frame2=ctk.CTkFrame(root,height=720,width=500,fg_color=BGCOLOR,corner_radius=0)

def update(text=10):
    global tx2
    tx2.configure(text=f"Air index: {text}")


def next():
    global frame2
    global desc 
    frame1.place_forget()
    frame2.place(x=0,y=0)
    aqi = returnAQI()
    global ai
    update(aqi)
    if(aqi<=50):
        img1=ctk.CTkImage(light_image=Image.open("2.png"),dark_image=Image.open("2.png"),size=(60,70))
        l1=ctk.CTkLabel(frame2,image=img1,text="")
        l1.place(x=10,y=300)
        ai="Take a walk"
    elif(aqi>50 and aqi <=100):
        img2=ctk.CTkImage(light_image=Image.open("3.png"),dark_image=Image.open("3.png"),size=(60,70))
        l2=ctk.CTkLabel(frame2,image=img2,text="")
        l2.place(x=10,y=300)
        ai="Don't Take a walk"
    elif(aqi>100 and aqi <=150):
        img3=ctk.CTkImage(light_image=Image.open("4.png"),dark_image=Image.open("4.png"),size=(60,70))
        l3=ctk.CTkLabel(frame2,image=img3,text="")
        l3.place(x=10,y=300)
        ai = "Stay Home"
    else:
        img4=ctk.CTkImage(light_image=Image.open("1.png"),dark_image=Image.open("1.png"),size=(60,70))
        l4=ctk.CTkLabel(frame2,image=img4,text="")
        l4.place(x=10,y=300)
        ai = "Find Shelter"
    desc.insert("end",ai)


tx1=ctk.CTkLabel(frame1,text="Air-Ware",
                 text_color="black",
                 fg_color=BGCOLOR, #   #EBEBEB
                 font=("Arial",HEADER_SIZE,"bold"),)
tx1.place(x=155,y=100)

cloud=Image.open("R.png")
cloud1=ctk.CTkImage(light_image=cloud,dark_image=cloud,size=(550,300))
label1=ctk.CTkLabel(frame1,image=cloud1,text="")
label1.place(x=5,y=495)

button1=ctk.CTkButton(frame1,text="Continue",height=40,width=60,fg_color="#191DF3",hover_color="#4A0B4B",command=next)
button1.place(x=220,y=320)

cloud1=Image.open("rrr.png")
cloud11=ctk.CTkImage(light_image=cloud1,dark_image=cloud1,size=(300,150))
label2=ctk.CTkLabel(frame2,image=cloud11,text="")
label2.place(x=100,y=30)


tx2=ctk.CTkLabel(frame2,text="Air Index:",
                 text_color="black",
                 fg_color="white", #   #EBEBEB
                 font=("Arial",24,"bold"),)
tx2.place(x=180,y=120)


desc=ctk.CTkTextbox(frame2,height=400,width=400,fg_color="white",corner_radius=20,
                    bg_color=BGCOLOR,text_color="black",state="normal",font=("arial",24,"bold"))
desc.place(x=80,y=300)

desc.insert("end",f"Ai Suggestion \n\n")


root.mainloop()