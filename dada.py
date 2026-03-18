import customtkinter as ctk
from tkinter import messagebox

# Vizual sozlamalar
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ProPlayfairApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Playfair Cipher - Professional Edition")
        self.geometry("1100x950")
        
        # Ranglar palitrasi
        self.p_blue = "#3498db" 
        self.cyan = "#00d2ff" 
        self.bg_dark = "#1a2a3a" 
        self.history = [] # Amallar tarixi uchun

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

    def setup_ui(self):
        self.configure(fg_color=self.bg_dark)

        # 1. SARLAVHA (Yuqori qism)
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(pady=20)
        ctk.CTkLabel(header, text="PLAYFAIR CIPHER", font=("Orbitron", 32, "bold"), text_color=self.p_blue).pack()
        ctk.CTkLabel(header, text="Professional Cryptography Tool", font=("Roboto", 12), text_color="gray").pack()

        # 2. ASOSIY ISHCHI PANEL
        main_frame = ctk.CTkFrame(self, fg_color="#243447", border_width=1, border_color="#34495e")
        main_frame.pack(pady=10, padx=40, fill="x")

        # Kalit va Matn
        self.key_entry = ctk.CTkEntry(main_frame, placeholder_text="Kalit so'z...", width=250, height=45)
        self.key_entry.insert(0, self.current_key)
        self.key_entry.grid(row=0, column=0, padx=20, pady=20)

        self.text_entry = ctk.CTkEntry(main_frame, placeholder_text="Matnni kiriting...", width=450, height=45)
        self.text_entry.grid(row=0, column=1, padx=20, pady=20)

        # Tugmalar paneli
        btns_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btns_frame.grid(row=1, column=0, columnspan=2, pady=(0, 20))

        ctk.CTkButton(btns_frame, text="YANGILASH", command=self.update_grids, fg_color="#2980b9", width=120).pack(side="left", padx=10)
        ctk.CTkButton(btns_frame, text="SHIFRLASH", command=self.encrypt, fg_color="#27ae60", width=120).pack(side="left", padx=10)
        ctk.CTkButton(btns_frame, text="DESHIFRLASH", command=self.decrypt, fg_color="#e67e22", width=120).pack(side="left", padx=10)
        ctk.CTkButton(btns_frame, text="TOZALASH", command=self.clear_all, fg_color="#c0392b", width=120).pack(side="left", padx=10)

        # 3. JADVALLAR
        self.tables_container = ctk.CTkFrame(self, fg_color="transparent")
        self.tables_container.pack(pady=20)
        self.render_grids()

        # 4. NATIJA VA TARIX
        bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        bottom_frame.pack(fill="x", padx=60, pady=10)

        # Natija paneli
        self.res_frame = ctk.CTkFrame(bottom_frame, fg_color="#101a26", border_width=2, border_color=self.p_blue, height=150)
        self.res_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        self.res_label = ctk.CTkLabel(self.res_frame, text="NATIJA", font=("Roboto", 11, "bold"), text_color=self.p_blue)
        self.res_label.pack(pady=(10, 0))
        self.res_val = ctk.CTkLabel(self.res_frame, text="---", font=("Courier New", 40, "bold"), text_color=self.cyan)
        self.res_val.pack(pady=15)

        # Tarix paneli
        self.hist_frame = ctk.CTkFrame(bottom_frame, width=250, fg_color="#101a26", border_width=1)
        self.hist_frame.pack(side="right", fill="both")
        ctk.CTkLabel(self.hist_frame, text="TARIX", font=("Roboto", 11, "bold")).pack(pady=5)
        self.hist_text = ctk.CTkTextbox(self.hist_frame, width=230, height=100, font=("Roboto", 10), fg_color="transparent")
        self.hist_text.pack(padx=5, pady=5)

    def render_grids(self):
        for widget in self.tables_container.winfo_children(): widget.destroy()
        self.draw_grid(self.tables_container, "1-JADVAL (STANDART)", self.grid1)
        self.draw_grid(self.tables_container, f"2-JADVAL (KALIT: {self.current_key})", self.grid2)

    def draw_grid(self, parent, title, data):
        f = ctk.CTkFrame(parent, border_width=1, border_color=self.p_blue, fg_color="#1a2a3a")
        f.pack(side="left", padx=30)
        ctk.CTkLabel(f, text=title, font=("Roboto", 12, "bold")).pack(pady=8)
        g_inner = ctk.CTkFrame(f, fg_color="transparent")
        g_inner.pack(padx=10, pady=10)
        for r in range(5):
            for c in range(5):
                v = data[r][c] if data[r][c] != "I" else "I/J"
                ctk.CTkLabel(g_inner, text=v, width=45, height=45, fg_color="#2c3e50", corner_radius=6, text_color=self.cyan).grid(row=r, column=c, padx=2, pady=2)

    def clear_all(self):
        self.text_entry.delete(0, 'end')
        self.res_val.configure(text="---")

    def add_to_history(self, action, original, result):
        entry = f"{action}: {original} -> {result}\n"
        self.history.insert(0, entry)
        self.hist_text.insert("0.0", entry)
        if len(self.history) > 10: self.hist_text.delete("11.0", "end")

    def process_text(self, text, is_encrypt=True):
        text = text.upper().replace(" ", "").replace("J", "I")
        pairs = []
        i = 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text):
                b = text[i+1]
                if is_encrypt and a == b:
                    pairs.append((a, a))
                    i += 1
                else:
                    pairs.append((a, b)); i += 2
            else:
                pairs.append((a, a)); i += 1
        return pairs

    def encrypt(self):
        original = self.text_entry.get()
        if not original: return
        pairs = self.process_text(original, True)
        res = ""
        for a, b in pairs:
            p1, p2 = self.find_pos(a, self.grid1), self.find_pos(b, self.grid2)
            if p1 and p2:
                r1, c1, r2, c2 = p1[0], p1[1], p2[0], p2[1]
                if r1 == r2: res += self.grid1[r1][(c1 + 1) % 5] + self.grid2[r2][(c2 + 1) % 5]
                else: res += self.grid1[r2][c1] + self.grid2[r1][c2]
        self.res_val.configure(text=res, text_color=self.cyan)
        self.add_to_history("ENC", original[:10], res[:10])

    def decrypt(self):
        original = self.text_entry.get()
        if not original or len(original) % 2 != 0:
            messagebox.showwarning("Xato", "Shifr juft bo'lishi kerak!")
            return
        pairs = self.process_text(original, False)
        res = ""
        for a, b in pairs:
            p1, p2 = self.find_pos(a, self.grid1), self.find_pos(b, self.grid2)
            if p1 and p2:
                r1, c1, r2, c2 = p1[0], p1[1], p2[0], p2[1]
                if r1 == r2: res += self.grid1[r1][(c1 - 1) % 5] + self.grid2[r2][(c2 - 1) % 5]
                else: res += self.grid1[r2][c1] + self.grid2[r1][c2]
        self.res_val.configure(text=res, text_color="#f39c12")
        self.add_to_history("DEC", original[:10], res[:10])

    def update_grids(self):
        self.current_key = self.key_entry.get().upper().strip().replace(" ", "")
        if self.current_key:
            self.grid2 = self.create_key_grid(self.current_key)
            self.render_grids()

if __name__ == "__main__":
    app = ProPlayfairApp()
    app.mainloop()
