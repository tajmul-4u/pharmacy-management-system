from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk

class PharmacyManagementSystem:
    def __init__(self,root):
        self.root=root
        self.root.title("Pharmacy Management System")
        self.root.geometry("1550x700+0+0")
        
        lbltitle=Label(self.root,text="Pharmacy Management System",bd=15,relief=RIDGE,
                       bg='white',fg='darkgreen',font=('times new roman',50,'bold'),padx=2,pady=4)
        
        lbltitle.pack(side=TOP,fill=X)
        
        img1=Image.open("/home/tajmul/Projects/Python/pharmacy/pharmacy-logo.png")
        img1=img1.resize((80,80),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        b1=Button(self.root,image=self.photoimg1,bd=0,relief=RIDGE)
        b1.place(x=75,y=15)
        #================DataFrame===========================
        DataFrame=Frame(self.root,bd=15,relief=RIDGE,padx=20)
        DataFrame.place(x=0,y=120,width=1300,height=400)
        
        DataFrameLeft=LabelFrame(DataFrame,bd=10,relief=RIDGE,padx=20,text="Medicine Information",fg='darkgreen',
                                 font=('arial',20,'bold'))
        DataFrameLeft.place(x=0,y=5,width=700,height=350)
        
        DataFrameRight=LabelFrame(DataFrame,bd=10,relief=RIDGE,padx=20,text="Medicine Add Department",fg='darkgreen',
                                 font=('arial',20,'bold'))
        DataFrameRight.place(x=710,y=5,width=520,height=350)
        
        #=================ButtonsFrame===========================
        ButtonFrame=Frame(self.root,bd=15,relief=RIDGE,padx=5)
        ButtonFrame.place(x=0,y=520,width=1550,height=70)
        
        #==================Main Buttons===========================
        btnAddData=Button(ButtonFrame,text="Medicine Add",font=('arial',15,'bold'),
                          bg='darkgreen',fg='white')
        btnAddData.grid(row=0,column=0)
        
        btnAddData=Button(ButtonFrame,text="UPDATE",font=('arial',15,'bold'),
                          bg='darkgreen',fg='white')
        btnAddData.grid(row=0,column=1)
        
        btnAddData=Button(ButtonFrame,text="DELETE",font=('arial',15,'bold'),
                          bg='red',fg='white')
        btnAddData.grid(row=0,column=2)
        
        btnAddData=Button(ButtonFrame,text="RESET",font=('arial',15,'bold'),
                          bg='darkgreen',fg='white')
        btnAddData.grid(row=0,column=3)
        
        btnAddData=Button(ButtonFrame,text="EXIT",font=('arial',15,'bold'),
                          bg='darkgreen',fg='white')
        btnAddData.grid(row=0,column=4)
        
        #==================Search System===========================
        lblSearchBy=Label(ButtonFrame,text='Search By',font=('arial',15,'bold'),padx=2,bg='red',fg='white')
        lblSearchBy.grid(row=0,column=5,sticky=W)
        
        search_combo=ttk.Combobox(ButtonFrame,font=('arial',15,'bold'),width=10,state='readonly')
        search_combo.grid(row=0,column=6)
        search_combo['values']=['Ref','Medname','Lot']
        search_combo.current(0)
        
        txtSearch=Entry(ButtonFrame,font=('arial',15,'bold'),bd=3,relief=RIDGE,width=12)
        txtSearch.grid(row=0,column=7)
        
        searchbtn=Button(ButtonFrame,text='SEARCH',font=('arial',13,'bold'),width=14,bg='darkgreen',fg='white')
        searchbtn.grid(row=0,column=8)
        
        showAll=Button(ButtonFrame,text='SHOW ALL',font=('arial',13,'bold'),
                       width=14,bg='darkgreen',fg='white')
        showAll.grid(row=0,column=9)
        
if __name__=="__main__":
    root=Tk()
    obj=PharmacyManagementSystem(root)
    root.mainloop()        
