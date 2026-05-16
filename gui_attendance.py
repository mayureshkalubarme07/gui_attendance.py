import tkinter as tk
count = 0
total_students = 0

# Function to start attendance
def start_attendance():
    global total_students
    total_students = int(entry_total.get())
    result_label.config(text="Attendance Started")

# Function to save attendance
def save_attendance():
    global count
# Stop after total students
    if count >= total_students:
           result_label.config(text="Attendance Completed")
           return

# Get student name
    name = entry_name.get()

# Get attendance status
    status = entry_status.get()

# Shortcut keys
    if status == "p":
        status = "Present"

    elif status == "a":
        status = "Absent"

# Save in text file
    file = open("attendance.txt", "a")
    file.write(name + " : " + status + "\n")
    file.close()
    count = count + 1

# Show message
    result_label.config( text="Attendance Saved")

# Clear input boxes
    entry_name.delete(0, tk.END)
    entry_status.delete(0, tk.END)


# Main Window
root = tk.Tk()
root.title("Student Attendance System")
root.geometry("400x300")

# Number of students
label_total = tk.Label(root,text="Enter Number of Students")
label_total.pack()
entry_total = tk.Entry(root)
entry_total.pack()
# Start button
start_button = tk.Button(root,text="Start Attendance",command=start_attendance)
start_button.pack()

# Student name
label_name = tk.Label(root,text="Enter Student Name")
label_name.pack()
entry_name = tk.Entry(root)
entry_name.pack()

# Attendance status
label_status = tk.Label(root,text="Enter P for Present or A for Absent")
label_status.pack()
entry_status = tk.Entry(root)
entry_status.pack()
# Save button
save_button = tk.Button(root,text="Save Attendance",command=save_attendance)
save_button.pack()

# Result label
result_label = tk.Label(root,text="")
result_label.pack()

# Run window
root.mainloop()