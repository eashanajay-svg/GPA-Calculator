import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

class GPA_Calculator_GUI: 
    # This function is used to build the main components of the window
    def __init__(self, master):
        self.master = master
        master.title("GPA Calculator")
        
        # In Tkinter, variables are declared as control variables (StringVar, IntVar, etc.) to store and automatically update values in widgets.
        self.numclasses = tk.IntVar(value=0)

        # Displays text for user
        self.class_input = tk.Label(master, text= "How many classes are you taking? ")
        self.class_input.pack()
        
        # Creates entry box for user
        self.num_classes_entry = tk.Entry(master, textvariable= self.numclasses)
        self.num_classes_entry.pack()

        # Submit_button1 submits the number of classes being taken
        self.submit_button1 = tk.Button(master, text = "Submit", command=self.submit_classes)
        self.submit_button1.pack()
    
    # The submit_classes function runs when the first submit button is pressed; it executes based on the number of classes entered
    def submit_classes(self):
        try:
            num_classes = int(self.num_classes_entry.get())
            if num_classes <= 0:
                messagebox.showerror("Invalid Input", "Please enter a positive integer.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a positive integer.")
            return
        
        
        # The following list will store all of the users classes 
        self.class_entries = []

        # The following list stores the class types for each of the users classes
        self.weightedclasses = []

        # Anchors in tkinter help position text based on cardinal directions
        for i in range(num_classes):    
            class_frame = tk.Frame(self.master)
            # You can fill "x" for horizontal or fill "y" for vertical
            class_frame.pack(anchor="w", padx= 10, fill="x")

            # Class name: 
            class_name = tk.Label(class_frame, text= "Class " + str(i+1) + " name: ")
            class_name.pack(side="top", anchor="w") 

            # Entry boxes take user input for each subject name entered and store it in a list
            self.class_entry = tk.StringVar()
            self.class_entry = tk.Entry(class_frame, textvariable= self.class_entry)
            self.class_entry.pack(side='top', fill='x', padx=5)
            self.class_entries.append(self.class_entry)     


            # Displays a dropdown for different class types, stores them in a list 
            self.class_options = ["Honors", "AP/IB", "Regular"]
            self.classtypes = ttk.Combobox(class_frame, values= self.class_options, state= "readonly")
            self.classtypes.set("Select class type")
            self.classtypes.pack(pady=20)
            self.weightedclasses.append(self.classtypes)

        # Submit_button 2 submits the name and type of each class     
        self.submit_button2 = tk.Button(self.master, text = "Submit", command=self.submit_classnames)
        self.submit_button2.pack()

    # Calculate GPA function (returns gpa for each class based on num grade)
    def calculate_gpa(self, class_grade):
        if class_grade < 0 or class_grade > 100:
            return None
        
        # Lowest grade value, highest grade value, GPA equivalent for those grades
        scale = [
            (0, 64.999, 0.0), (65, 66.999, 1.0), (67, 69.999, 1.3),
            (70, 72.999, 1.7), (73, 76.999, 2.0), (77, 79.999, 2.3),
            (80, 82.999, 2.7), (83, 86.999, 3.0), (87, 89.999, 3.3),
            (90, 92.999, 3.7), (93, 100, 4.0)
        ]

        for min_grade, max_grade, gpa in scale:
            if min_grade <= class_grade <= max_grade:
                return gpa
        else: 
            return None

    # Once the button2 is pressed, the following function runs
    def submit_classnames(self):
        
        for i in range(len(self.weightedclasses)):
            if self.weightedclasses[i].get() not in self.class_options:
                    messagebox.showerror("Invalid input", "Please select a class type")       
                    return
        # Display a dropdown menu to pick letter or percentage grades
        self.grade_options = ["Letter Grades", "Percentage Grades"]
        self.gradetypes = ttk.Combobox(self.master, values= self.grade_options, state= "readonly")
        self.gradetypes.set("Select type of grading")
        self.gradetypes.pack(pady=20)

        self.submit_button3 = tk.Button(self.master, text = "Submit", command=self.process_gradetypes)
        self.submit_button3.pack()

    # Once button 3 is pressed, this function runs and evaluates the gradetype
    def process_gradetypes(self):

        gradetype_selected = self.gradetypes.get()
        
        # Checks to ensure that the user cannot leave it blank
        if gradetype_selected not in self.grade_options:
            messagebox.showerror("Invalid Input", "Please select a grading type")
            return
        # If user is entering grades of out 100
        elif gradetype_selected == "Percentage Grades":
        # This list will store all of the grades entered by students 
            self.grade_entries = []
            self.class_gpa = []
            # Take in input for each grade for all classes 
            for i in range(len(self.class_entries)):
                grade_frame = tk.Frame(self.master)
                grade_frame.pack(anchor="w", padx= 10, fill="x")

                class_grade = tk.Label(grade_frame, text= "Enter your grade in " + str(self.class_entries[i].get()) + ": ")
                class_grade.pack(side="top", anchor="w")

                self.grade_entry = tk.DoubleVar()
                self.grade_entry = tk.Entry(grade_frame, textvariable= self.grade_entry)
                self.grade_entry.pack(side='top', fill='x', padx=5)
                self.grade_entries.append(self.grade_entry)

            # The return_gpa1 function calculates for number grades 
            self.submit_grades1 = tk.Button(self.master, text = "Submit", command=self.return_gpa1)
            self.submit_grades1.pack()
        # Executes if the user selects letter grades 
        elif gradetype_selected == "Letter Grades":
            self.grade_entries = [] 
            
            # Takes in grade input for every class
            for i in range(len(self.class_entries)):
                grade_frame = tk.Frame(self.master)
                grade_frame.pack(anchor="w", padx= 10, fill="x")

                class_grade = tk.Label(grade_frame, text= "Enter your grade in " + str(self.class_entries[i].get()) + ": ")
                class_grade.pack(side="top", anchor="w")

                self.grade_entry = tk.StringVar()
                self.grade_entry = tk.Entry(grade_frame, textvariable= self.grade_entry)
                self.grade_entry.pack(side='top', fill='x', padx=5)
                self.grade_entries.append(self.grade_entry)

            # The function return_gpa2 processes letter grades
            self.submit_grades2 = tk.Button(self.master, text = "Submit", command=self.return_gpa2)
            self.submit_grades2.pack()

    
    def return_gpa1(self):
        # List to store gpa per class 
        uwgpa = []
        wgpa_list = []
        # For every grade in self.grade_entries, the calculate GPA function executes 
        for i in range(len(self.grade_entries)):
            try:
                class_grade = float(self.grade_entries[i].get())
                if class_grade < 0 or class_grade > 100:
                    messagebox.showerror("Invalid Input", "Please enter a valid grade 0-100")
                    return
            except ValueError:
                messagebox.showerror("Invalid Input", "Please enter a valid grade 0-100")
                return
                
            result = self.calculate_gpa(class_grade)
            if result is None:
                messagebox.showerror("Error", "Invalid grade calculation")
                return
            else:
                result = float(result)
            uwgpa.append(result)
        
        for i in range(len(uwgpa)):
            if self.weightedclasses[i].get() == "AP/IB":
                wgpa = uwgpa[i] + 1
            elif self.weightedclasses[i].get() == "Honors":
                wgpa = uwgpa[i] + 0.5
            else:
                wgpa = uwgpa[i]

            wgpa_list.append(wgpa)

        # The final uwgpa is calculated by summing all values in uwgpa and averaging them
        if len(uwgpa) == 0:
            messagebox.showerror("Error", "No valid grades entered")
            return
        uwgpa_final = sum(uwgpa) / len(uwgpa)
        wgpa_final = sum(wgpa_list) / len(wgpa_list)

        messagebox.showinfo("GPA", f"Your unweighted GPA is {uwgpa_final:.2f}\nYour weighted GPA is {wgpa_final:.2f}")
            
    
    def return_gpa2(self):
        # Empty list to store all uwgpa's 
     
        numeric_grades = []
        # For every grade in self.grade_entries, the program evaluates if the user input matches a valid letter
        # If the user input is valid, the list is assigned a dummy value in its place that is equivalent to the letter grade in GPA calculation
        for i in range (len(self.grade_entries)):
            lgrade_entry = self.grade_entries[i].get().upper()
            
            # Letter grade: equivalent number grade 
            l_to_num = {
                "A+": 98, "A": 98, "A-": 91,
                "B+": 88, "B": 85, "B-": 80,
                "C+": 78, "C": 75, "C-": 70,
                "D+": 68, "D": 65.5,
                "F": 60
            }

            # If the letter grade entered by the user is present in the dictionary, a
            if lgrade_entry in l_to_num:
                class_grade = l_to_num[lgrade_entry]
            else: 
                messagebox.showerror("Invalid Input", "Please enter a valid grade: A+, A, A-, B+, B, B-, C+, C, C-, D+, D, F")
                return     
            numeric_grades.append(class_grade)
        
        uwgpa = []
        wgpa_list = []
        for i in range (len(numeric_grades)):    
            result = self.calculate_gpa(numeric_grades[i])
            if result is None:
                messagebox.showerror("Error", "Invalid grade calculation")
                return
            uwgpa.append(result)
            if self.weightedclasses[i].get() == "AP/IB":
                wgpa = result + 1
            elif self.weightedclasses[i].get() == "Honors":
                wgpa = result + 0.5
            elif self.weightedclasses[i].get() == "Regular":
                wgpa = result
            wgpa_list.append(wgpa)

        # The final uwgpa is calculated by summing all values in uwgpa and averaging them
        uwgpa_final = sum(uwgpa) / len(uwgpa)
        wgpa_final = sum(wgpa_list) / len(wgpa_list)

        messagebox.showinfo("GPA", f"Your unweighted GPA is {uwgpa_final:.2f}\nYour weighted GPA is {wgpa_final:.2f}")
   
# The following runs directly when executed 
if __name__ == '__main__':
    window = tk.Tk()
    app = GPA_Calculator_GUI(window)
    window.mainloop()