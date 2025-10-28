import tkinter as tk
from tkinter import colorchooser,filedialog
from PIL import Image,ImageTk
import os
import time

class drawingApp:
    def __init__(self, master):
        self.root = master
        self.title = "Rysowanie"

        self.drawingMode = "line"
        self.color = "black"

        self.canvasBackground = tk.Canvas(self.root, width=800, height=800, bg="white")
        self.canvasBackground.grid(row=0, column=0, sticky="nsew")

        self.buttonLine = tk.Button(self.root, text="linia", command=lambda: self.changeMode("line"))
        self.buttonLine.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        self.buttonCircle = tk.Button(self.root, text="kółko", command=lambda: self.changeMode("circle"))
        self.buttonCircle.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        self.buttonRectangle = tk.Button(self.root, text="prostokąt", command=lambda: self.changeMode("rectangle"))
        self.buttonRectangle.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        self.buttonColor = tk.Button(self.root, text="Kolor", command=self.changeColor)
        self.buttonColor.grid(row=1, column=2, padx=5, pady=5, sticky="ew")

        self.buttonWidth = tk.Scale(self.root, from_=1, to=80)
        self.buttonWidth.grid(row=0, column=3, padx=5,pady=5, sticky="ew")

        self.buttonSave = tk.Button(self.root, text="Zapisz plik", command=lambda: self.saveFile())
        self.buttonSave.grid(row=1, column=3, padx=5,pady=5, sticky="ew")

        self.buttonLoad = tk.Button(self.root, text="Wczytaj plik", command = lambda: self.loadFile())
        self.buttonLoad.grid(row=2, column=3, padx=5, pady=5, sticky="ew")

        self.buttonClear = tk.Button(self.root, text="Wyczyść", command=lambda: self.cleanScreen())
        self.buttonClear.grid(row=3, column=3, padx=5, pady=5, sticky="ew")

        self.buttonLabel = tk.Label(self.root, text="Wpisz tekst: ")
        self.buttonLabel.grid(row=2, column=2, padx=5, pady=5, sticky="ew")

        self.buttonEntry = tk.Entry(self.root)
        self.buttonEntry.grid(row=3, column=2, padx=5, pady=5, sticky="ew")

        self.buttonText = tk.Button(self.root, text="Tekst", command=lambda: self.changeMode("text"))
        self.buttonText.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

        self.canvasBackground.bind("<Button-1>", self.startDrawing)
        self.canvasBackground.bind("<B1-Motion>", self.updateDrawing)


    def cleanScreen(self):
        self.canvasBackground.delete("all")

    def loadFile(self):
        self.imagePath = filedialog.askopenfilename(filetypes=[("PNG plik", "*.png"), ("JPG plik", "*.jpg")])
        if self.imagePath:
            self.originalImage = Image.open(self.imagePath)

            self.canvasWidth = self.canvasBackground.winfo_width()
            self.canvasHeight = self.canvasBackground.winfo_height()

            resizedImage = self.originalImage.resize((self.canvasWidth, self.canvasHeight))

            self.imageLoad = ImageTk.PhotoImage(resizedImage)

        self.canvasBackground.create_image(0, 0, anchor="nw" ,image=self.imageLoad)

    def saveFile(self):
        self.fileSave = filedialog.asksaveasfile(defaultextension=".png", filetypes=[("PNG plik", "*.png"), ("JPG plik", "*.jpg")])

        if self.fileSave:
            self.filePath = self.fileSave.name
            self.fileSave.close()

            self.psFilename = self.filePath + ".ps"
            self.canvasBackground.postscript(file=self.psFilename)

            imgPillow = Image.open(self.psFilename)
            imgPillow.save(self.filePath)

        os.remove(self.psFilename)

    def changeColor(self):
        self.color = colorchooser.askcolor()[1]

    def changeMode(self,toolWanted):
        self.drawingMode = toolWanted

    def startDrawing(self, event):
        self.start_x = event.x
        self.start_y = event.y

        if self.drawingMode == "line":
            self.objectDrawing = self.canvasBackground.create_line(self.start_x, self.start_y, event.x, event.y, fill=self.color, width=self.buttonWidth.get())
        
        if self.drawingMode == "circle":
            self.objectDrawing = self.canvasBackground.create_oval(self.start_x, self.start_y, event.x, event.y, outline=self.color, width=self.buttonWidth.get())

        if self.drawingMode == "rectangle":
            self.objectDrawing = self.canvasBackground.create_rectangle(self.start_x, self.start_y, event.x, event.y, outline=self.color, width=self.buttonWidth.get())

        if self.drawingMode == "text":
            self.objectDrawing = self.canvasBackground.create_text(self.start_x, self.start_y, text=f"{self.buttonEntry.get()}", font=("Times",self.buttonWidth.get()), fill=self.color)

    def updateDrawing(self, event):
        self.canvasBackground.coords(self.objectDrawing, self.start_x, self.start_y, event.x, event.y)

master = tk.Tk()
appDrawing = drawingApp(master)
master.mainloop()