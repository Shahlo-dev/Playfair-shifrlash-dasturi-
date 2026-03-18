import customtkinter as ctk
from tkinter import messagebox

class SwitchPlayfairApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Playfair Pro - Switch Mode Edition")
        self.geometry("1100x900")
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        self.current_key = "NILUFAR"
        self.grid1 = self.create_standard_grid()
        self.grid2 = self.create_key_grid(self.current_key)

        self.setup_ui()

    def create_standard_grid(self):
        return [list(self.alphabet[i:i+5]) for i in range(0, 25, 5)]

    def create_key_grid(self, key):
        key = key.upper().replace(" ", "").replace("J", "I")
        res = []
        for char in key:
            if char in self.alphabet and char not in res: res.append(char)
        for char in self.alphabet:
            if char not in res: res.append(char)
        return [res[i:i+5] for i in range(0, 25, 5)]

    def find_pos(self, char, grid):
        char = char.upper().replace("J", "I")
        for r in range(5):
            for c in range(5):
                if grid[r][c] == char: return r, c
        return None

    def update_button_text(self):
        # Switch holatiga qarab asosiy tugma matnini va rangini o'zgartiradi
        if self.mode_switch.get() == 1:
            self.main_btn.configure(text="DESHIFRLASH", fg_color="#e67e22")
            self.mode_label.configure(text="Rejim: DESHIFRLASH", text_color="#e67e22")
        else:
            self.main_btn.configure(text="SHIFRLASH", fg_color="#27ae60")
            self.mode_label.configure(text="Rejim: SHIFRLASH", text_color="#27ae60")

    def setup_ui(self):
        # 1. YUQORI PANEL
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(pady=20, padx=40, fill="x")
        
        ctk.CTkLabel(header, text="PLAYFAIR PRO", font=("Orbitron", 28, "bold"), text_color="#3498db").pack(side="left")

        # Rejimni almashtiruvchi SWITCH
        switch_frame = ctk.CTkFrame(header, fg_color="transparent")
        switch_frame.pack(side="right")
        
        self.mode_label = ctk.CTkLabel(switch_frame, text="Rejim: SHIFRLASH", font=("Roboto", 12, "bold"), text_color="#27ae60")
        self.mode_label.pack(side="left", padx=10)

        self.mode_switch = ctk.CTkSwitch(switch_frame, text="", command=self.update_button_text, 
                                         progress_color="#2ecc71") # Rasmda ko'rsatilgan yashil switch
        self.mode_switch.pack(side="left")

        # 2. INPUT PANEL
        input_frame = ctk.CTkFrame(self, border_width=1, border_color="#34495e")
        input_frame.pack(pady=10, padx=40, fill="x")

        self.key_entry = ctk.CTkEntry(input_frame, placeholder_text="Kalit so'z...", width=250, height=45)
        self.key_entry.insert(0, self.current_key)
        self.key_entry.grid(row=0, column=0, padx=20, pady=25)

        self.text_entry = ctk.CTkEntry(input_frame, placeholder_text="Gapni kiriting...", width=450, height=45)
        self.text_entry.grid(row=0, column=1, padx=20, pady=25)

        # ASOSIY HARAKAT TUGMASI
        self.main_btn = ctk.CTkButton(input_frame, text="SHIFRLASH", command=self.execute_logic, 
                                      fg_color="#27ae60", width=150, height=40, font=("Roboto", 13, "bold"))
        self.main_btn.grid(row=1, column=1, pady=(0, 20), sticky="e", padx=20)
        
        ctk.CTkButton(input_frame, text="JADVALLARNI YANGILASH", command=self.update_grids, 
                      fg_color="#2980b9", width=180).grid(row=1, column=0, pady=(0, 20), padx=20)

        # 3. JADVALLAR
        self.tables_container = ctk.CTkFrame(self, fg_color="transparent")
        self.tables_container.pack(pady=20)
        self.render_grids()

        # 4. NATIJA PANEL'I
        self.res_frame = ctk.CTkFrame(self, fg_color="#101a26", border_width=2, border_color="#3498db")
        self.res_frame.pack(pady=20, padx=60, fill="x")
        
        ctk.CTkLabel(self.res_frame, text="NATIJA", font=("Roboto", 11, "bold"), text_color="#3498db").pack(pady=(15, 0))
        self.res_val = ctk.CTkLabel(self.res_frame, text="---", font=("Courier New", 32, "bold"), text_color="#00d2ff", wraplength=800)
        self.res_val.pack(pady=20)

    def render_grids(self):
        for widget in self.tables_container.winfo_children(): widget.destroy()
        self.draw_grid(self.tables_container, "1-JADVAL (STANDART)", self.grid1)
        self.draw_grid(self.tables_container, f"2-JADVAL (KALIT: {self.current_key})", self.grid2)

    def draw_grid(self, parent, title, data):
        f = ctk.CTkFrame(parent, border_width=1, border_color="#3498db")
        f.pack(side="left", padx=30)
        ctk.CTkLabel(f, text=title, font=("Roboto", 12, "bold")).pack(pady=8)
        g_inner = ctk.CTkFrame(f, fg_color="transparent")
        g_inner.pack(padx=10, pady=10)
        for r in range(5):
            for c in range(5):
                v = data[r][c] if data[r][c] != "I" else "I/J"
                ctk.CTkLabel(g_inner, text=v, width=48, height=48, fg_color="#2c3e50", corner_radius=8, text_color="#00d2ff").grid(row=r, column=c, padx=3, pady=3)

    def process_word(self, word, is_encrypt):
        word = word.upper().replace("J", "I")
        pairs = []
        i = 0
        while i < len(word):
            a = word[i]
            if i + 1 < len(word):
                b = word[i+1]
                if is_encrypt and a == b: pairs.append((a, a)); i += 1
                else: pairs.append((a, b)); i += 2
            else: pairs.append((a, a)); i += 1
        
        res_word = ""
        for a, b in pairs:
            p1, p2 = self.find_pos(a, self.grid1), self.find_pos(b, self.grid2)
            if p1 and p2:
                r1, c1, r2, c2 = p1[0], p1[1], p2[0], p2[1]
                if is_encrypt:
                    if r1 == r2: res_word += self.grid1[r1][(c1 + 1) % 5] + self.grid2[r2][(c2 + 1) % 5]
                    else: res_word += self.grid1[r2][c1] + self.grid2[r1][c2]
                else:
                    if r1 == r2: res_word += self.grid1[r1][(c1 - 1) % 5] + self.grid2[r2][(c2 - 1) % 5]
                    else: res_word += self.grid1[r2][c1] + self.grid2[r1][c2]
        return res_word

    def execute_logic(self):
        # Switch holatiga qarab shifrlash yoki deshifrlashni bajaradi
        is_encrypt = (self.mode_switch.get() == 0)
        full_text = self.text_entry.get()
        if not full_text: return
        
        words = full_text.split(" ")
        res_list = [self.process_word(w, is_encrypt) for w in words]
        res = " ".join(res_list)
        
        color = "#00d2ff" if is_encrypt else "#f39c12"
        self.res_val.configure(text=res, text_color=color)

    def update_grids(self):
        self.current_key = self.key_entry.get().upper().strip().replace(" ", "")
        if self.current_key:
            self.grid2 = self.create_key_grid(self.current_key)
            self.render_grids()

    def clear_all(self):
        self.text_entry.delete(0, 'end')
        self.res_val.configure(text="---")

if __name__ == "__main__":
    app = SwitchPlayfairApp()
    app.mainloop()
