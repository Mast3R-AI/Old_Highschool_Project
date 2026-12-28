import tkinter as tk
from tkinter import ttk

class Tkinter_window:
    def __init__(self):
        # Create the main self.window
        self.window = tk.Tk()
        self.window.title("Wprowadzanie linkow")

        # Set self.window size and position
        self.window.geometry("400x200")
        self.window.resizable(False, False)

        # Change self.window background color
        self.window.configure(bg="lightgrey")

        # Change self.window style
        style = ttk.Style()
        style.theme_use("clam")  # Choose a different theme for a nicer look

        # Variables to store text box values
        self.textbox1_value = tk.StringVar()
        self.textbox2_value = tk.StringVar()


        # Create labels for explanations
        label1_explanation = tk.Label(self.window, text="Wprowadz link do youtube:", font=("Arial", 10), bg="lightgrey")
        label1_explanation.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        label2_explanation = tk.Label(self.window, text="Wprowadz link do tekstowo:", font=("Arial", 10), bg="lightgrey")
        label2_explanation.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        # Create text boxes
        self.textbox1 = tk.Entry(self.window, textvariable=self.textbox1_value, font=("Arial", 12))
        self.textbox1.grid(row=0, column=2, padx=5, pady=5)

        self.textbox2 = tk.Entry(self.window, textvariable=self.textbox2_value, font=("Arial", 12))
        self.textbox2.grid(row=1, column=2, padx=5, pady=5)

        def Get_Values_Text_Box():
            self.textbox1_value = self.textbox1.get()
            self.textbox2_value = self.textbox2.get()
            self.window.destroy()

        # Create a close button
        close_button = tk.Button(self.window, text="Start", command=Get_Values_Text_Box)
        close_button.grid(row=2, column=1, columnspan=2, pady=10)

        # Run the main event loop
        self.window.mainloop()

    # Function that return (appropriate type of) value of variables
    def get_links(self):
        youtube_url = str(self.textbox1_value)
        website_url = str(self.textbox2_value)
        return youtube_url, website_url
    


    #A block of functions to get author and title form user
    def Input_Author_and_Title(self):
        def start_function():
            self.text = self.text_entry.get("1.0", "end-1c")
            print("Text entered:", self.text)
            window.destroy()

        # Create main window
        self.text = ""
        window = tk.Tk()
        window.title("Uzyskiewanie info")

        # Create label
        label = tk.Label(window, text="Podaj (Autor - Tytul):")
        label.grid(row=0, column=0, padx=10, pady=10)

        # Create text box
        self.text_entry = tk.Text(window, height=10, width=30)
        self.text_entry.grid(row=1, column=0, padx=10, pady=10)

        # Create button
        start_button = tk.Button(window, text="Start", command=start_function)
        start_button.grid(row=2, column=0, padx=10, pady=10)

        window.mainloop()

    def return_final_title(self):
        return self.text