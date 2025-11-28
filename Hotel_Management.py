

import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class HotelManagement:
    def __init__(self, root):

        self.root = root
        self.root.title("🏨 Hotel Management System")
        self.root.geometry("1200x760")
        self.root.configure(bg="#F3F4F6")


        self.bookings = []
        self.total_revenue = 0


        self.room_prices = {
            "Single": 1500,
            "Double": 2500,
            "Deluxe": 4000
        }


        self.c_name = tk.StringVar()
        self.c_phone = tk.StringVar()
        self.c_room = tk.StringVar()
        self.c_days = tk.StringVar()
        self.c_cost = tk.StringVar(value="0")


        header = ctk.CTkFrame(self.root, fg_color="#0b69a3", corner_radius=0)
        header.pack(fill="x", side="top")

        ctk.CTkLabel(
            header,
            text="🏨 HOTEL MANAGEMENT SYSTEM",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(pady=20)


        content = ctk.CTkFrame(self.root, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=20, pady=15)


        left_col = ctk.CTkFrame(content, width=480, corner_radius=12, fg_color="white")
        left_col.grid(row=0, column=0, padx=(0, 12), pady=5, sticky="n")
        left_col.grid_propagate(False)


        right_col = ctk.CTkFrame(content, corner_radius=12, fg_color="white")
        right_col.grid(row=0, column=1, padx=(12, 0), pady=5, sticky="nsew")
        content.grid_columnconfigure(1, weight=1)


        form_title = ctk.CTkLabel(left_col, text="New / Edit Booking", font=("Segoe UI", 18, "bold"))
        form_title.pack(pady=(18, 8))

        form_frame = ctk.CTkFrame(left_col, fg_color="transparent")
        form_frame.pack(padx=18, pady=6)

        label_font = ("Segoe UI", 14)
        entry_width = 300


        ctk.CTkLabel(form_frame, text="Customer Name:", font=label_font).grid(row=0, column=0, sticky="w", pady=6)
        ctk.CTkEntry(form_frame, textvariable=self.c_name, width=entry_width, font=("Segoe UI", 13))\
            .grid(row=0, column=1, padx=10, pady=6)


        ctk.CTkLabel(form_frame, text="Phone Number:", font=label_font).grid(row=1, column=0, sticky="w", pady=6)
        ctk.CTkEntry(form_frame, textvariable=self.c_phone, width=entry_width, font=("Segoe UI", 13))\
            .grid(row=1, column=1, padx=10, pady=6)


        ctk.CTkLabel(form_frame, text="Room Type:", font=label_font).grid(row=2, column=0, sticky="w", pady=6)
        self.room_select = ctk.CTkComboBox(
            form_frame,
            values=list(self.room_prices.keys()),
            variable=self.c_room,
            width=entry_width,
            font=("Segoe UI", 13),
            command=self.calculate_cost
        )
        self.room_select.grid(row=2, column=1, padx=10, pady=6)


        ctk.CTkLabel(form_frame, text="Days:", font=label_font).grid(row=3, column=0, sticky="w", pady=6)
        days_entry = ctk.CTkEntry(form_frame, textvariable=self.c_days, width=entry_width, font=("Segoe UI", 13))
        days_entry.grid(row=3, column=1, padx=10, pady=6)
        days_entry.bind("<KeyRelease>", lambda e: self.calculate_cost())


        ctk.CTkLabel(form_frame, text="Total Cost (৳):", font=label_font).grid(row=4, column=0, sticky="w", pady=6)
        ctk.CTkEntry(form_frame, textvariable=self.c_cost, width=entry_width, font=("Segoe UI", 13), state="readonly")\
            .grid(row=4, column=1, padx=10, pady=6)


        btn_row = ctk.CTkFrame(left_col, fg_color="transparent")
        btn_row.pack(pady=(10, 6))

        btn_cfg = {"width": 150, "height": 42, "corner_radius": 10, "font": ("Segoe UI", 13)}

        ctk.CTkButton(btn_row, text="Add Booking", command=self.add_booking, **btn_cfg).grid(row=0, column=0, padx=8)
        ctk.CTkButton(btn_row, text="Update Booking", command=self.update_booking, **btn_cfg).grid(row=0, column=1, padx=8)
        ctk.CTkButton(btn_row, text="Delete", command=self.delete_options, fg_color="#d63031", hover_color="#a71d1d", **btn_cfg).grid(row=0, column=2, padx=8)
        ctk.CTkButton(btn_row, text="Clear Fields", command=self.clear_fields, **btn_cfg).grid(row=0, column=3, padx=8)


        stats_left = ctk.CTkFrame(left_col, fg_color="transparent")
        stats_left.pack(pady=(12, 8), fill="x")

        self.revenue_label = ctk.CTkLabel(stats_left, text="Total Revenue: ৳0", font=("Segoe UI", 14, "bold"))
        self.revenue_label.grid(row=0, column=0, padx=8, pady=8, sticky="w")

        self.count_label = ctk.CTkLabel(stats_left, text="Total Bookings: 0", font=("Segoe UI", 14, "bold"))
        self.count_label.grid(row=0, column=1, padx=8, pady=8, sticky="w")


        right_top = ctk.CTkFrame(right_col, fg_color="transparent")
        right_top.pack(fill="x", pady=(12, 6), padx=12)


        self.search_var = tk.StringVar()
        search_entry = ctk.CTkEntry(right_top, textvariable=self.search_var, placeholder_text="Search by name or phone", width=360)
        search_entry.grid(row=0, column=0, padx=(0, 10))
        ctk.CTkButton(right_top, text="Search", width=120, command=self.search).grid(row=0, column=1, padx=6)
        ctk.CTkButton(right_top, text="Reset", width=120, command=self.refresh_table).grid(row=0, column=2, padx=6)


        table_frame = ctk.CTkFrame(right_col, fg_color="white", corner_radius=10)
        table_frame.pack(fill="both", expand=True, padx=12, pady=(8, 12))


        style = ttk.Style(self.root)
        style.configure("Treeview", font=("Segoe UI", 12), rowheight=30)
        style.configure("Treeview.Heading", font=("Segoe UI", 13, "bold"))

        cols = ("Name", "Phone", "Room", "Days", "Cost")
        self.table = ttk.Treeview(table_frame, columns=cols, show="headings", height=16)

        for c in cols:
            self.table.heading(c, text=c)
            self.table.column(c, anchor="center")

        self.table.pack(fill="both", expand=True, padx=8, pady=8)
        self.table.bind("<<TreeviewSelect>>", self.fill_fields)


        for i in range(2):
            content.grid_rowconfigure(i, weight=1)


    def calculate_cost(self, *args):
        room = self.c_room.get()
        days_str = self.c_days.get().strip()
        days = 0
        if days_str.isdigit():
            days = int(days_str)
        else:
            days = 0
        if room in self.room_prices:
            cost = self.room_prices[room] * days
        else:
            cost = 0

        self.c_cost.set(str(cost))

    def add_booking(self):
        name = self.c_name.get().strip()
        phone = self.c_phone.get().strip()
        room = self.c_room.get().strip()
        days_str = self.c_days.get().strip()
        cost_str = self.c_cost.get().strip()

        if not name or not phone or not room or not days_str or not days_str.isdigit() or int(days_str) <= 0:
            messagebox.showerror("Error", "Please fill all fields correctly.\nDays must be a positive integer.")
            return

        data = (name, phone, room, days_str, cost_str)
        self.bookings.append(data)
        self.table.insert("", tk.END, values=data)

        # update revenue/count
        self.total_revenue += int(cost_str or 0)
        self.update_stats()

        self.clear_fields()
        messagebox.showinfo("Success", "Booking added successfully.")

    def fill_fields(self, event):
        selected = self.table.focus()
        if not selected:
            return

        values = self.table.item(selected, "values")
        if not values or len(values) < 5:
            return

        # populate fields
        self.c_name.set(values[0])
        self.c_phone.set(values[1])
        self.c_room.set(values[2])
        self.c_days.set(values[3])
        self.c_cost.set(values[4])

    def update_booking(self):
        selected = self.table.focus()
        if not selected:
            messagebox.showerror("Error", "Select a booking to update.")
            return

        # validate fields
        name = self.c_name.get().strip()
        phone = self.c_phone.get().strip()
        room = self.c_room.get().strip()
        days_str = self.c_days.get().strip()
        cost_str = self.c_cost.get().strip()

        if not name or not phone or not room or not days_str or not days_str.isdigit() or int(days_str) <= 0:
            messagebox.showerror("Error", "Please fill all fields correctly before updating.")
            return

        index = self.table.index(selected)
        if not (0 <= index < len(self.bookings)):
            messagebox.showerror("Error", "Selected booking no longer exists.")
            return

        # adjust revenue
        old_cost = int(self.bookings[index][4] or 0)
        new_cost = int(cost_str or 0)
        self.total_revenue += (new_cost - old_cost)

        updated = (name, phone, room, days_str, cost_str)
        self.bookings[index] = updated
        self.table.item(selected, values=updated)

        self.update_stats()
        messagebox.showinfo("Updated", "Booking updated successfully.")

    def delete_options(self):

        win = ctk.CTkToplevel(self.root)
        win.title("Delete Options")
        win.geometry("340x200")
        win.transient(self.root)
        win.grab_set()

        ctk.CTkLabel(win, text="Choose Delete Option", font=("Segoe UI", 16, "bold")).pack(pady=18)
        ctk.CTkButton(win, text="Delete Selected", width=220,
                      command=lambda: [self.delete_selected(), win.destroy()]).pack(pady=8)
        ctk.CTkButton(win, text="Delete All", width=220, fg_color="#d63031", hover_color="#a71d1d",
                      command=lambda: [self.delete_all(), win.destroy()]).pack(pady=8)

    def delete_selected(self):
        selected = self.table.focus()
        if not selected:
            messagebox.showerror("Error", "Select a row to delete.")
            return

        if not messagebox.askyesno("Confirm Delete", "Delete this booking?"):
            return

        index = self.table.index(selected)
        if not (0 <= index < len(self.bookings)):
            messagebox.showerror("Error", "Invalid selection.")
            return

        cost = int(self.bookings[index][4] or 0)
        self.total_revenue -= cost

        self.bookings.pop(index)
        self.table.delete(selected)

        self.update_stats()
        messagebox.showinfo("Deleted", "Booking deleted.")

    def delete_all(self):
        if not messagebox.askyesno("Confirm Delete All", "Delete ALL bookings?"):
            return

        self.table.delete(*self.table.get_children())
        self.bookings.clear()
        self.total_revenue = 0
        self.update_stats()
        messagebox.showinfo("Deleted", "All bookings deleted.")

    def clear_fields(self):
        self.c_name.set("")
        self.c_phone.set("")
        self.c_room.set("")
        self.c_days.set("")
        self.c_cost.set("0")
        try:
            self.table.selection_remove(self.table.selection())
        except Exception:
            pass

    def refresh_table(self):

        for r in self.table.get_children():
            self.table.delete(r)
        for b in self.bookings:
            self.table.insert("", tk.END, values=b)

    def search(self):
        key = self.search_var.get().strip().lower()
        if key == "":
            self.refresh_table()
            return

        results = [b for b in self.bookings if key in b[0].lower() or key in b[1].lower()]

        for r in self.table.get_children():
            self.table.delete(r)
        for b in results:
            self.table.insert("", tk.END, values=b)

    def update_stats(self):
        self.revenue_label.configure(text=f"Total Revenue: ৳{self.total_revenue}")
        self.count_label.configure(text=f"Total Bookings: {len(self.bookings)}")


if __name__ == "__main__":
    root = ctk.CTk()
    app = HotelManagement(root)
    root.mainloop()
