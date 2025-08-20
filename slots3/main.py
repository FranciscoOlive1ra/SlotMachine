
# -*- coding: utf-8 -*-
import random
import importlib.resources as resources
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

PAYOUTS = {
    ("cherry","cherry","cherry"): 10,
    ("lemon","lemon","lemon"): 8,
    ("star","star","star"): 15,
    ("bell","bell","bell"): 12,
    ("seven","seven","seven"): 25,
    "two_of_a_kind": 3,
}

COST_PER_SPIN = 1

def _asset_path(name: str):
    # slots3/assets/<name>.png packaged with the module
    with resources.as_file(resources.files("slots3").joinpath("assets", name)) as p:
        return str(p)

class SlotApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Slots 3 (Python + Poetry)")
        self.resizable(False, False)
        self.balance = 20

        self.images_cache = {}
        self.reel_labels = []

        top = tk.Frame(self, padx=10, pady=10, bg="#111")
        top.pack()

        for i in range(3):
            lbl = tk.Label(top, bg="#111")
            lbl.grid(row=0, column=i, padx=6)
            self.reel_labels.append(lbl)

        self.status = tk.StringVar()
        self.status.set(f"Saldo: {self.balance}")
        tk.Label(self, textvariable=self.status, font=("Segoe UI", 12, "bold")).pack(pady=(8,2))

        btns = tk.Frame(self)
        btns.pack(pady=6)
        tk.Button(btns, text="Girar (custa 1)", width=16, command=self.spin).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Adicionar +10", width=12, command=lambda: self.add_credits(10)).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Sair", width=8, command=self.destroy).grid(row=0, column=2, padx=5)

        self.choices = ["cherry","lemon","star","bell","seven"]
        self._set_reels(["cherry","lemon","star"])  # initial

    def _get_image(self, name):
        if name not in self.images_cache:
            path = _asset_path(f"{name}.png")
            img = Image.open(path).resize((160,160))
            self.images_cache[name] = ImageTk.PhotoImage(img)
        return self.images_cache[name]

    def _set_reels(self, names):
        for lbl, name in zip(self.reel_labels, names):
            lbl.configure(image=self._get_image(name))
            lbl.image = self._get_image(name)

    def add_credits(self, amount):
        self.balance += amount
        self.status.set(f"Saldo: {self.balance}")

    def spin(self):
        if self.balance < COST_PER_SPIN:
            messagebox.showwarning("Sem saldo", "Adicione créditos para jogar.")
            return
        self.balance -= COST_PER_SPIN

        result = [random.choice(self.choices) for _ in range(3)]
        self._set_reels(result)

        payout = self._compute_payout(tuple(result))
        self.balance += payout
        if payout > 0:
            self.status.set(f"Saldo: {self.balance}  |  Você ganhou {payout}! {result}")
        else:
            self.status.set(f"Saldo: {self.balance}  |  Sem prêmio. {result}")

    def _compute_payout(self, trio):
        for key, value in PAYOUTS.items():
            if isinstance(key, tuple) and trio == key:
                return value
        if trio[0]==trio[1] or trio[1]==trio[2] or trio[0]==trio[2]:
            return PAYOUTS["two_of_a_kind"]
        return 0

def main():
    app = SlotApp()
    app.mainloop()

if __name__ == "__main__":
    main()
