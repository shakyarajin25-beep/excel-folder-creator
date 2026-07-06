import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os
from pathlib import Path

class FolderCreator:
    def __init__(self, root):
        self.root = root
        self.root.title("Folder Creator from Excel")
        self.root.geometry("500x300")
        
        # Variables
        self.excel_path = tk.StringVar()
        self.folder_path = tk.StringVar()
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        tk.Label(self.root, text="Folder Creator from Excel", 
                font=("Arial", 16, "bold")).pack(pady=10)
        
        # Excel file selection
        tk.Label(self.root, text="Select Excel File:").pack(anchor="w", padx=20)
        
        excel_frame = tk.Frame(self.root)
        excel_frame.pack(fill="x", padx=20, pady=5)
        
        tk.Entry(excel_frame, textvariable=self.excel_path, width=50).pack(side="left")
        tk.Button(excel_frame, text="Browse", command=self.select_excel).pack(side="left", padx=5)
        
        # Folder location selection
        tk.Label(self.root, text="Select Destination Folder:").pack(anchor="w", padx=20, pady=(10,0))
        
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(fill="x", padx=20, pady=5)
        
        tk.Entry(folder_frame, textvariable=self.folder_path, width=50).pack(side="left")
        tk.Button(folder_frame, text="Browse", command=self.select_folder).pack(side="left", padx=5)
        
        # Preview button
        tk.Button(self.root, text="Preview Folders", command=self.preview_folders, 
                 bg="#4CAF50", fg="white", width=20).pack(pady=10)
        
        # Create button
        tk.Button(self.root, text="Create Folders", command=self.create_folders, 
                 bg="#2196F3", fg="white", width=20, height=2).pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(self.root, text="", fg="gray")
        self.status_label.pack(pady=5)
    
    def select_excel(self):
        file_path = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[("Excel files", "*.xlsx *.xls"), ("All files", "*.*")]
        )
        if file_path:
            self.excel_path.set(file_path)
    
    def select_folder(self):
        folder_path = filedialog.askdirectory(title="Select Destination Folder")
        if folder_path:
            self.folder_path.set(folder_path)
    
    def read_excel_names(self):
        try:
            # Read Excel file without assuming a header row
            df = pd.read_excel(self.excel_path.get(), header=None)
            
            # Extract names from column A (A1, A2, A3...)
            if len(df.columns) > 0:
                names = df.iloc[:, 0].dropna().tolist()  # Get first column, remove NaN
                names = [str(name).strip() for name in names]  # Convert to string and strip
                return names
            else:
                messagebox.showerror("Error", "Excel file appears to be empty")
                return []
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read Excel file:\n{str(e)}")
            return []
    
    def preview_folders(self):
        if not self.excel_path.get():
            messagebox.showwarning("Warning", "Please select an Excel file first")
            return
        
        if not self.folder_path.get():
            messagebox.showwarning("Warning", "Please select a destination folder")
            return
        
        names = self.read_excel_names()
        if names:
            width = len(str(len(names)))
            preview_text = f"Found {len(names)} folders to create:\n\n"
            numbered = [f"{idx + 1:0{width}d} - {name}" for idx, name in enumerate(names)]
            preview_text += "\n".join(numbered[:10])  # Show first 10 numbered names
            if len(numbered) > 10:
                preview_text += f"\n... and {len(numbered) - 10} more"
            
            messagebox.showinfo("Preview", preview_text)
    
    def create_folders(self):
        if not self.excel_path.get():
            messagebox.showwarning("Warning", "Please select an Excel file first")
            return
        
        if not self.folder_path.get():
            messagebox.showwarning("Warning", "Please select a destination folder")
            return
        
        names = self.read_excel_names()
        if not names:
            return
        
        # Confirm with user
        confirm = messagebox.askyesno("Confirm", 
            f"Are you sure you want to create {len(names)} folders in:\n{self.folder_path.get()}")
        
        if not confirm:
            return
        
        # Create folders
        created_count = 0
        skipped_count = 0
        error_list = []
        width = len(str(len(names)))
        
        for idx, name in enumerate(names):
            try:
                # Sanitize folder name (remove invalid characters)
                raw_name = "".join(c for c in name if c not in '<>:"/\\|?*')
                folder_name = f"{idx + 1:0{width}d} - {raw_name}"
                folder_path = os.path.join(self.folder_path.get(), folder_name)
                
                # Create folder if it doesn't exist
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)
                    created_count += 1
                else:
                    skipped_count += 1
                    
            except Exception as e:
                error_list.append(f"{name}: {str(e)}")
        
        # Show result
        result_message = f"Folders created successfully!\n\n"
        result_message += f"Created: {created_count}\n"
        result_message += f"Skipped (already exists): {skipped_count}\n"
        
        if error_list:
            result_message += f"\nErrors: {len(error_list)}\n"
            result_message += "\n".join(error_list[:5])
            if len(error_list) > 5:
                result_message += f"\n... and {len(error_list) - 5} more errors"
        
        messagebox.showinfo("Complete", result_message)
        self.status_label.config(text=f"Created {created_count} folders, Skipped {skipped_count}", fg="green")

def main():
    root = tk.Tk()
    app = FolderCreator(root)
    root.mainloop()

if __name__ == "__main__":
    main()