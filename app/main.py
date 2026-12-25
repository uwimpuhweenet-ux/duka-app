import json, os
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
if not os.path.exists(PATH):
    default = {"stock":{"Isukari":20,"Umuceri":15,"Amavuta":10},"prices":{"Isukari":1500,"Umuceri":1800,"Amavuta":2500},"costs":{"Isukari":1200,"Umuceri":1500,"Amavuta":2000},"sales":0,"profit":0,"expenses":0,"history":[]}
    with open(PATH, "w") as f:
        json.dump(default, f)

class Duka(App):
    def build(self):
        with open(PATH) as f:
            self.d = json.load(f)
        self.d.setdefault("expenses", 0)
        self.mode = None
        box = BoxLayout(orientation="vertical", padding=10, spacing=8)
        self.info = Label(text="Hitamo button", font_size=18, size_hint_y=0.35)
        box.add_widget(self.info)
        self.inp = TextInput(hint_text="Andika hano niba bisabwa", multiline=False, size_hint_y=0.12, font_size=18)
        box.add_widget(self.inp)
        ok = Button(text="EMEZA", size_hint_y=0.12, font_size=20)
        ok.bind(on_press=self.confirm)
        box.add_widget(ok)
        grid = GridLayout(cols=2, spacing=8)
        names = ["1. Reba stock","2. Gurisha Isukari","3. Amafaranga","4. Igicuruzwa gishya","5. Kongera stock","6. Gurisha Umuceri","7. Gurisha Amavuta","8. Amateka","9. Shakisha","10. Hindura igiciro","11. Kwishyura","12. Sohoka"]
        for i, n in enumerate(names, 1):
            b = Button(text=n, font_size=17)
            b.bind(on_press=lambda x, i=i: self.press(i))
            grid.add_widget(b)
        box.add_widget(grid)
        return box

    def save(self):
        with open(PATH, "w") as f:
            json.dump(self.d, f)

    def press(self, i):
        self.mode = i
        self.inp.text = ""
        if i == 1:
            self.info.text = "\n".join(f"{k}: {v}" for k, v in self.d["stock"].items())
        elif i in (2, 6, 7):
            self.info.text = "Andika umubare, ukande EMEZA. Urugero: 2"
        elif i == 3:
            self.info.text = f"Yinjiye: {self.d['sales']} RWF\nYasohotse: {self.d['expenses']} RWF\nAsigaye: {self.d['sales']-self.d['expenses']} RWF\nInyungu: {self.d['profit']} RWF"
        elif i == 4:
            self.info.text = "Andika: Izina,Igiciro,Ikiguzi,Stock\nUrugero: Icyayi,500,300,20"
        elif i == 5:
            self.info.text = "Andika: Izina,Umubare\nUrugero: Isukari,10"
        elif i == 8:
            self.info.text = "\n".join(self.d["history"][-8:]) or "Nta mateka"
        elif i == 9:
            self.info.text = "Andika izina ushaka, ukande EMEZA"
        elif i == 10:
            self.info.text = "Andika: Izina,Igiciro gishya\nUrugero: Isukari,1600"
        elif i == 11:
            self.info.text = "Andika: Umubare,Impamvu\nUrugero: 2000,Ubukode"
        elif i == 12:
            self.stop()

    def sell(self, name, qty):
        if self.d["stock"].get(name, 0) < qty:
            self.info.text = f"{name} ntibihagije!"
            return
        self.d["stock"][name] -= qty
        total = self.d["prices"][name] * qty
        self.d["sales"] += total
        self.d["profit"] += (self.d["prices"][name] - self.d["costs"][name]) * qty
        t = datetime.now().strftime("%d/%m %H:%M")
        self.d["history"].append(f"{t} - {qty} {name} = {total} RWF")
        self.save()
        self.info.text = f"Wagurishije {qty} {name} = {total} RWF\nHasigaye: {self.d['stock'][name]}"

    def confirm(self, x):
        txt = self.inp.text.strip()
        try:
            if self.mode in (2, 6, 7):
                name = {2:"Isukari", 6:"Umuceri", 7:"Amavuta"}[self.mode]
                self.sell(name, int(txt or "1"))
            elif self.mode == 4:
                n, p, c, s = [v.strip() for v in txt.split(",")]
                self.d["stock"][n] = int(s)
                self.d["prices"][n] = int(p)
                self.d["costs"][n] = int(c)
                self.save()
                self.info.text = f"{n} yongeweho: stock {s}, igiciro {p} RWF"
            elif self.mode == 5:
                n, q = [v.strip() for v in txt.split(",")]
                self.d["stock"][n] += int(q)
                self.save()
                self.info.text = f"{n} ubu ni {self.d['stock'][n]}"
            elif self.mode == 9:
                found = [f"{k}: {v}, {self.d['prices'][k]} RWF" for k, v in self.d["stock"].items() if txt.lower() in k.lower()]
                self.info.text = "\n".join(found) or "Ntibibonetse"
            elif self.mode == 10:
                n, p = [v.strip() for v in txt.split(",")]
                self.d["prices"][n] = int(p)
                self.save()
                self.info.text = f"Igiciro cya {n} ubu ni {p} RWF"
            elif self.mode == 11:
                amt, reason = [v.strip() for v in txt.split(",", 1)]
                self.d["expenses"] += int(amt)
                self.d["history"].append(f"Kwishyura: {amt} RWF - {reason}")
                self.save()
                self.info.text = f"Wishyuye {amt} RWF: {reason}"
        except Exception as e:
            self.info.text = "Ikosa, reba uko wanditse. Urugero ruri hejuru."
        self.inp.text = ""

Duka().run()