"""
Seohee Lee
Period 2
2 Feb 25
Python SQLite DB Connection
"""

#imports
import sqlite3
import tkinter as tk
from tkinter import messagebox
class BrawlersDb:

    def __init__(self):
        self.id = 0
        self.rarity = ""
        self.category = ""
        self.name = ""
        self.health = 0
        self.connection = None
        self.cursor = None
        self.connect()

    def connect(self):
        try:
            if (self.connection is None): #Only connects if there is no connection already
                self.connection = sqlite3.connect("python_sqlite\\istschenkdb.sqlite")
                self.cursor = self.connection.cursor()
            return
        except sqlite3.Error as e:
            messagebox.showerror("Connection Error", f"Error connecting to database: {e}")
            return

    def disconnect(self):
        try:
            if (self.connection): #Only disconnects if there is a connection
                self.connection.close()
                self.connection = None
                self.cursor = None
            return
        except sqlite3.Error as e:
            messagebox.showerror("Connection Error", f"Error disconnecting from database: {e}")
            return


    def brawlersSelect(self):
        try:
            #select
            self.cursor.execute("SELECT id, rarity, category, name, health FROM Brawlers") #selects all columns
            return self.cursor.fetchall() #fetches values
        except sqlite3.Error as e:
            messagebox.showerror("Selection Error", f"Error fetching data: {e}")
            return
    
    def brawlersInsert(self, rarity, category, name, health):
        try: #insert
            self.cursor.execute("INSERT INTO Brawlers (rarity, category, name, health) VALUES (?, ?, ?, ?)", (rarity, category, name, health)) #inserts values into the table
            self.connection.commit() #saves the insertion after connection closes
            return
        except sqlite3.Error as e:
            messagebox.showerror("Creation Error", f"Error inserting data: {e}")
            return

    def brawlersUpdate(self, id, rarity, category, name, health):
        try: #update
            self.cursor.execute("UPDATE Brawlers SET rarity = ?, category = ?, name = ?, health = ? WHERE id = ?", (rarity, category, name, health, id))
            self.connection.commit() #saves the update after connection closes\
            return
        except sqlite3.Error as e:
            messagebox.showerror("Update Error", f"Error updating data: {e}")
            return
    
    def brawlersDelete(self, id):
        try: #delete
            self.cursor.execute("DELETE FROM Brawlers WHERE id = ?", (id,)) #deletes the row with the given id
            self.connection.commit() #saves the deletion after connection closes
            return 
        except sqlite3.Error as e:
            messagebox.showerror("Deletion Error", f"Error deleting data: {e}")
            return 