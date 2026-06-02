"""
Seohee Lee
Period 2
2 Feb 25
Python SQLite GUI
"""

#Imports
from brawlersDb import BrawlersDb
import tkinter as tk
from tkinter import font
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame
from faker import Faker
import random

class BrawlersGui:
    #Constructor of GUI
    def __init__(self):
        self.currentRec = 0
        self.midInsert = False
        self.midUpdate = False
        self.brawlersDb = BrawlersDb()
        
        #Initialize Tkinter and set title and Version
        self.mainWin = tk.Tk()
        self.mainWin.title("Brawl Stars: Brawler Stats Db V1.0")

        #--------------------------------Setting up main menu----------------------------------------#
        self.menubar = tk.Menu(self.mainWin)
        #---------------------------------------Main Frame

        self.frame = tk.Frame(self.mainWin, width = 2000, height = 2000, bg="#FFEE8C")
        self.frame.place(x=0, y=0)
        self.titleFont = font.Font(family="Helvetica", size=20, weight="bold")
        self.title = tk.Text(self.mainWin, width=30, height=4, fg="#008080", bg="#FFEE8C", font=self.titleFont, borderwidth=0, relief="raised")
        self.title.insert(tk.END, "Brawl Stars\nBrawler Stats\nDatabase")
        self.title.place(x=450, y=50)

        #---------------------------Image and Sound
        pygame.mixer.init()  # Initialize the mixer for sound playback
        self.img = Image.open("python_sqlite\\BS Logo.png")  # Open image file
        self.img = self.img.resize((120, 120))  # Resizes the image
        self.brawler_img = ImageTk.PhotoImage(self.img)
        
        # Faker library for generating fake data
        self.faker = Faker()
        # Create label for image
        self.lblImage = tk.Label(self.frame, image=self.brawler_img)
        self.lblImage.place(x=0, y=0)  # Adjust position as needed

        #---------------------------------------Buttons
        #Connect Button
        self.btnConnect = tk.Button(self.frame, text="Connect", width=10, height=2, bg="gray", fg="white", command=self.connect)
        self.btnConnect.place(x=400, y=200)

        #Disconnect Button
        self.btnDisconnect = tk.Button(self.frame, text="Disconnect", width=10, height=2, bg="gray", fg="white", command=self.disconnect)
        self.btnDisconnect.place(x=500, y=200)
        
        #First Record Button
        self.btnFirst = tk.Button(self.frame, text="|<<", width=6, height=2, bg="gray", fg="white", command=self.firstRecordWithSound)
        self.btnFirst.place(x=300, y=500)

        #Fast Backward Button
        self.btnFastBackward = tk.Button(self.frame, text="<<", width=6, height=2, bg="gray", fg="white", command=self.fastBRecordWithSound)
        self.btnFastBackward.place(x=400, y=500)
        
        #Prior Record Button
        self.btnPrior = tk.Button(self.frame, text="<", width=6, height=2, bg="gray", fg="white", command=self.priorRecordWithSound)
        self.btnPrior.place(x=500, y=500)
        
        #Next Record Button
        self.btnNext = tk.Button(self.frame, text=">", width=6, height=2, bg="gray", fg="white", command=self.nextRecordWithSound)
        self.btnNext.place(x=600, y=500)
        
        #Fast Forward Button
        self.btnFastForward = tk.Button(self.frame, text=">>", width=6, height=2, bg="gray", fg="white", command=self.fastFRecordWithSound)
        self.btnFastForward.place(x=700, y=500)
        #Last Record Button
        self.btnLast = tk.Button(self.frame, text=">>|", width=6, height=2, bg="gray", fg="white",command=self.lastRecordWithSound)
        self.btnLast.place(x=800, y=500)
        
        #Insert Button
        self.btnInsert = tk.Button(self.frame, text="Create Record", width=10, height=2, bg="gray", fg="white", command=self.insert)
        self.btnInsert.place(x=400, y=600)
        
        #Update Button
        self.btnUpdate = tk.Button(self.frame, text="Update Record", width=10, height=2, bg="gray", fg="white", command=self.update)
        self.btnUpdate.place(x=500, y=600)

        #Delete Button
        self.btnDelete = tk.Button(self.frame, text="Delete Record", width=10, height=2, bg="gray", fg="white", command=self.delete)
        self.btnDelete.place(x=600, y=600)

        #Commit Button
        self.btnCommit = tk.Button(self.frame, text="Commit", width=10, height=2, bg="gray", fg="white", command=self.commit)
        self.btnCommit.place(x=700, y=600)
        self.btnCommit.config(state=tk.DISABLED)  # Disable the button initially


        #Add Fake Data Button
        self.btnFake = tk.Button(self.frame, text="Random Data", width=10, height=2, bg="gray", fg="white", command=self.fakeBrawlerData)
        self.btnFake.place(x=800, y=600)
        #-------------------------------Labels and Entries

        #Rarity Label and Entry
        self.lblRarity = tk.Label(self.frame, text="Rarity", width=10, height=1, bg="lightgray")
        self.lblRarity.place(x=400, y=400)
        
        self.entRarity = tk.Entry(self.frame, width=20, relief="sunken")
        self.entRarity.place(x=400, y=420)
        
        #Category Label and Entry
        self.lblCategory = tk.Label(self.frame, text="Category", width=10, height=1, bg="lightgray")
        self.lblCategory.place(x=500, y=400)

        self.entCategory = tk.Entry(self.frame, width=20, relief="sunken")
        self.entCategory.place(x=500, y=420)
        
        #Name Label and Entry
        self.lblName = tk.Label(self.frame, text="Name", width=10, height=1, bg="lightgray")
        self.lblName.place(x=600, y=400)

        self.entName = tk.Entry(self.frame, width=20, relief="sunken")
        self.entName.place(x=600, y=420)
        
        #Health Label and Entry
        self.lblHealth = tk.Label(self.frame, text="Health", width=10, height=1, bg="lightgray")
        self.lblHealth.place(x=700, y=400)

        self.entHealth = tk.Entry(self.frame, width=20, relief="sunken")
        self.entHealth.place(x=700, y=420)
        
        #Status Label
        self.lblStatus = tk.Label(self.frame, text="", width=22, height=1, bg="white")
        self.lblStatus.place(x=800, y=200)

        #load record
        self.loadRecord()
        
        #Run the Tk Loop
        self.mainWin.mainloop()
        #button click sound
    
    def clickSound(self):
        pygame.mixer.Sound(r"btnclick.mp3").play()

    def connect(self):
        self.brawlersDb.connect()
        self.lblStatus.config(text="Connected to Database", fg="green")

    def disconnect(self):
        self.brawlersDb.disconnect()
        self.lblStatus.config(text="Disconnected from Database", fg="red")
        # Clears entry fields to show that no data is available
        self.clearRecords()
    
    def clearRecords(self):

        # Clears entry fields to show that no data is available
        self.entRarity.delete(0, tk.END)
        self.entCategory.delete(0, tk.END)
        self.entName.delete(0, tk.END)
        self.entHealth.delete(0, tk.END)

    
    def loadRecord(self):
        try:
            self.records = self.brawlersDb.brawlersSelect()  # Fetch records from the database
            if (len(self.records) > 0):
                self.displayRecord(0) #Displays the first record
            return
        except Exception as e:
            messagebox.showerror("Loading Error", f"Failed to load records: {e}")
            return
    
    def displayRecord(self, index):
        #Displays a record at a specific index in the entry fields
        if (0 <= index < len(self.records)):
            self.currentRec = index
            record = self.records[index]
            self.id = record[0]  # ID

            self.entRarity.delete(0, tk.END)
            self.entRarity.insert(0, record[1])  # Rarity

            self.entCategory.delete(0, tk.END)
            self.entCategory.insert(0, record[2])  # Category

            self.entName.delete(0, tk.END)
            self.entName.insert(0, record[3])  # Name

            self.entHealth.delete(0, tk.END)
            self.entHealth.insert(0, record[4])  # Health
    
    def firstRecord(self):
        if (self.records):
            self.displayRecord(0)
    
    def lastRecord(self):
        if (self.records):
            self.displayRecord(len(self.records) - 1)

    def nextRecord(self):
        if (self.records and self.currentRec < len(self.records) - 1):
            self.displayRecord(self.currentRec + 1)

    def fastFRecord(self):
        if (self.records and self.currentRec < len(self.records) - 2):
            self.displayRecord(self.currentRec + 2)

    def fastBRecord(self):
        if (self.records and self.currentRec > 1):
            self.displayRecord(self.currentRec - 2)
    def priorRecord(self):
        if (self.records and self.currentRec > 0):
            self.displayRecord(self.currentRec - 1)

    def firstRecordWithSound(self):
        self.clickSound()
        self.firstRecord()

    def lastRecordWithSound(self):
        self.clickSound()
        self.lastRecord()
    
    def nextRecordWithSound(self):
        self.clickSound()
        self.nextRecord()

    def fastFRecordWithSound(self):
        self.clickSound()
        self.fastFRecord()

    def fastBRecordWithSound(self):
        self.clickSound()
        self.fastBRecord()

    def priorRecordWithSound(self):
        self.clickSound()
        self.priorRecord()

    def commit(self):
        try:
            self.rarity = str(self.entRarity.get())
            self.category = str(self.entCategory.get())
            self.name = self.entName.get()
            self.health = int(self.entHealth.get())
            self.validRarity = ["Starting Brawler", "Rare", "Super Rare", "Epic", "Mythic", "Legendary"]
            self.validCategory = ["Damage Dealer", "Support", "Tank", "Assassin", "Marksman", "Controller", "Artillery"]
        
        #---------------------------------Commit Creation
        
            if (self.midInsert == True):
                if (not (self.rarity and self.category and self.name and self.health)): # Checks if any field isn't filled
                    raise ValueError("Please fill all fields")

                if (self.rarity not in self.validRarity):
                    raise ValueError("Invalid Rarity - Valid Rarities include: ['Starting Brawler'; 'Rare'; 'Super Rare'; 'Epic'; 'Mythic'; 'Legendary']") # Checks if rarity is invalid

                if (self.category not in self.validCategory):
                    raise ValueError("Invalid Category - Valid Categories include: ['Damage Dealer'; 'Support'; 'Tank'; 'Assassin'; 'Marksman'; 'Controller'; 'Artillery']") # Checks if category is invalid

                if (not(self.health >= 4400 and self.health <= 13400 and self.health % 200 == 0)): # Checks if health is invalid
                    raise ValueError("Invalid Health Value - please choose a multiple of 200 from range [4400,13400]")
                # Inserts the record into the database
                self.brawlersDb.brawlersInsert(self.rarity, self.category, self.name, self.health)
                self.lblStatus.config(text="Record Created", fg="green")
                self.loadRecord()
                self.displayRecord(len(self.records) - 1)
                self.btnCommit.config(state=tk.DISABLED)  # Disables the commit button after insertion
                self.midInsert = False
        #-------------------------------Commit Update
            elif (self.midUpdate == True):          
                if (not(self.rarity and self.category and self.name and self.health)): # Checks if any field isn't filled
                    raise ValueError("Please fill all fields")

                if (self.rarity not in self.validRarity):
                    raise ValueError("Invalid Rarity - Valid Rarities include: ['Starting Brawler'; 'Rare'; 'Super Rare'; 'Epic'; 'Mythic'; 'Legendary']") # Checks if rarity is invalid

                if (self.category not in self.validCategory):
                    raise ValueError("Invalid Category - Valid Categories include: ['Damage Dealer'; 'Support'; 'Tank'; 'Assassin'; 'Marksman'; 'Controller'; 'Artillery']") # Checks if category is invalid

                if (not(self.health >= 4400 and self.health <= 13400 and self.health % 200 == 0)): # Checks if health is invalid
                    raise ValueError("Invalid Health Value - please choose a multiple of 200 from range [4400,13400]")
                
                # Updates the record in the database
                self.brawlersDb.brawlersUpdate(self.id, self.rarity, self.category, self.name, self.health)
                self.lblStatus.config(text="Record Updated", fg="green")
                self.records = self.brawlersDb.brawlersSelect()  # Fetch records from the database
                self.displayRecord(self.currentRec) #Displays the current updated record
                self.btnCommit.config(state=tk.DISABLED)  # Disables the commit button after update
                self.midUpdate = False
        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid input: {e}")

    def insert(self):
        try:
            if (self.midUpdate == True):
                self.midUpdate = False

            self.clearRecords() # Clears the entry fields before inserting new data
            self.midInsert = True
            self.btnCommit.config(state=tk.NORMAL)  # Enables the commit button
        except Exception as e:
            messagebox.showerror("Insert button error", f"Insert preparation error: {e}")

    def update(self):
        try:
            if (self.midInsert == True):
                self.midInsert = False
        
            self.midUpdate = True
            self.btnCommit.config(state=tk.NORMAL) # Enables the commit button
        except Exception as e:
            messagebox.showerror("Update Button error", f"Update preparation error:{e}")
        

    def delete(self):
        try:
            result = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete the record '{self.entName.get()}'?")
            if (result == True):
                self.brawlersDb.brawlersDelete(self.id)
                self.lblStatus.config(text=f"Deleted: {self.entName.get()}", fg="green")
                self.loadRecord()
            else:
                self.lblStatus.config(text="Deletion Cancelled", fg="black")
        except Exception as e:
            messagebox.showerror("Deletion Error", f"Error during record deletion: {e}")


    def fakeBrawlerData(self):
        self.validRarity = ["Starting Brawler", "Rare", "Super Rare", "Epic", "Mythic", "Legendary"]
        self.validCategory = ["Damage Dealer", "Support", "Tank", "Assassin", "Marksman", "Controller", "Artillery"]
        self.validHealth = list(range(4400, 13401, 200))

        self.randomRarity = random.choice(self.validRarity)
        self.randomCategory = random.choice(self.validCategory)
        self.randomHealth = random.choice(self.validHealth)

        self.entRarity.delete(0, tk.END)
        self.entRarity.insert(0, self.randomRarity)
        self.entCategory.delete(0, tk.END)
        self.entCategory.insert(0, self.randomCategory)
        self.entName.delete(0, tk.END)
        self.entName.insert(0, self.faker.name())
        self.entHealth.delete(0, tk.END)
        self.entHealth.insert(0, str(self.randomHealth))
        
        """tk.END refers to the end position of text in a Tkinter widget (like an Entry or Text widget).
.delete(0, tk.END) clears the entire content of the entry from the first character (index 0) to the end.
.insert(0, value) inserts value at index 0 (the beginning) of the entry."""
