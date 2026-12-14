
import tkinter as tk
from tkinter import messagebox, simpledialog
import organizer

def main():
    root = tk.Tk()
    root.title("Home Organizer")
    root.geometry("800x600")

    top_bar = tk.Frame(root, bg="lightgrey", bd=1, relief = tk.RAISED)
    top_bar.pack(side=tk.TOP, fill=tk.X)
    back_btn = tk.Button(top_bar,text="< Back")
    back_btn.pack(side = tk.LEFT)
    search_entry = tk.Entry(top_bar)
    search_entry.pack(side = tk.LEFT,fill=tk.X, expand =True , padx=10)
    search_btn = tk.Button(top_bar,text="search")
    search_btn.pack(side =tk.RIGHT)

    content_frame = tk.Frame(root)
    content_frame.pack(fill=tk.BOTH,expand=True)

    home_data = {}

    def show_rooms():
        for widget in content_frame.winfo_children():
            widget.destroy()
        title_label = tk.Label(content_frame,text="Rooms", font=("Ariel",16,"bold"))
        title_label.grid(row=0, column=0,padx=10,pady=10,sticky="e")

        def handle_add_room():
            room_name = simpledialog.askstring("Add Room","Enter room name:",parent=root)
            if room_name == None:
                return False
            room_name = room_name.strip()

            if_added = organizer.add_room(home_data,room_name)
            if if_added == True:
                show_rooms()
            elif if_added == False:
                messagebox.showwarning("Error","Room already exists or space was left empty.", parent=root)

        add_room_btn = tk.Button(content_frame, text="+ Room",command = handle_add_room)
        add_room_btn.grid(row=0,column=2,padx=10,pady=10,sticky="e")
        for index, room_name in enumerate(home_data):
            row_num = (index//3)+1
            col_num = index % 3
            room_btn = tk.Button(content_frame,text=room_name,width = 16,height=3)
            room_btn.grid(row=row_num,column=col_num,padx=10,pady=10)







    show_rooms()
    root.mainloop()
if __name__ == "__main__":
    main()
