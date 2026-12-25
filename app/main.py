import json, os
from datetime import datetime
from kivy.app import App
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView

Window.clearcolor = (0.05, 0.09, 0.16, 1)

def num(x):
    x = float(x)
    return int(x) if x == int(x) else round(x, 3)

class NiceButton(Button):
    def __init__(self, bg=(0, 0.65, 0.6, 1), **kw):
        super().__init__(**kw)
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        self.bold = True
        self.font_size = 18
        with self.canvas.before:
            Color(*bg)
            self.rect = RoundedRectangle(radius=[18])
        self.bind(pos=self.update, size=self.update)
    def update(self, *a):
        self.rect.pos = self.pos
        self.rect.size = self.size

class Duka(App):
    def build(self):
        self.path = os.path.join(self.user_data_dir, "data.json")
        self.d = json.load(open(self.path)) if os.path.exists(self.path) else {}
        for k, v in [("items", {}), ("sales", 0), ("profit", 0),
                     ("expenses", 0), ("debts", {}), ("history", [])]:
            self.d.setdefault(k, v)
        if not self.d["items"] and "stock" in self.d:
            for name, qty in self.d["stock"].items():
                self.d["items"][name] = {
                    "category": "Ibiryo",
                    "unit": self.d.get("units", {}).get(name, ""),
                    "stock": qty,
                    "price": self.d.get("prices", {}).get(name, 0),
                    "cost": self.d.get("costs", {}).get(name, 0),
                    "photo": ""}
        self.mode = None
        self.photo_item = None

        root = BoxLayout(orientation="vertical", padding=14, spacing=8)

        top = BoxLayout(size_hint_y=None, height=105, spacing=8)
        top.add_widget(Label(
            text="[b][size=32][color=00E5C0]DUKA APP[/color][/size][/b]\n"
                 "[size=15][color=FFB300]Iduka iryo ari ryo ryose, byose hamwe[/color][/size]\n"
                 "[size=13][color=BBBBBB]Yakozwe na Eneth & Iyvan[/color][/size]",
            markup=True, halign="center"))
        top.add_widget(NiceButton(text="Sohoka", bg=(0.85, 0.15, 0.2, 1),
                                  size_hint=(None, None), size=(105, 52),
                                  on_press=lambda b: self.stop()))
        root.add_widget(top)

        self.photo = Image(size_hint_y=None, height=10, allow_stretch=True)
        root.add_widget(self.photo)

        self.info = Label(text="Murakaza neza!\nHitamo icyo ukora hepfo",
                          halign="center", valign="middle",
                          size_hint_y=None, height=165, font_size=17)
        self.info.bind(size=lambda w, s: setattr(w, "text_size", s))
        with self.info.canvas.before:
            Color(0.10, 0.16, 0.27, 1)
            self.info_rect = RoundedRectangle(radius=[20])
        self.info.bind(pos=lambda w, p: setattr(self.info_rect, "pos", p),
                       size=lambda w, s: setattr(self.info_rect, "size", s))
        root.add_widget(self.info)

        self.inp = TextInput(hint_text="Andika hano...", multiline=False,
                             size_hint_y=None, height=62, font_size=18,
                             padding=[15, 18, 15, 0])
        root.add_widget(self.inp)
        root.add_widget(NiceButton(text="EMEZA", bg=(1, 0.55, 0, 1),
                                   size_hint_y=None, height=62,
                                   on_press=self.confirm))

        menu = ["1. Reba stock yose", "2. Gurisha", "3. Amafaranga n'inyungu",
                "4. Ongera igicuruzwa gishya", "5. Kongera stock", "6. Amadeni",
                "7. Kwishyura ideni", "8. Amateka", "9. Shakisha",
                "10. Hindura igiciro", "11. Amafaranga yasohotse",
                "12. Siba igicuruzwa", "13. Tangira umunsi mushya",
                "14. Shyira ifoto ku gicuruzwa", "15. Sohoka"]
        box = BoxLayout(orientation="vertical", size_hint_y=None, spacing=8)
        box.bind(minimum_height=box.setter("height"))
        colors = [(0, 0.65, 0.6, 1), (0.15, 0.45, 0.95, 1), (0.55, 0.3, 0.9, 1)]
        for i, t in enumerate(menu, 1):
            bg = (0.85, 0.15, 0.2, 1) if i == 15 else colors[i % 3]
            box.add_widget(NiceButton(
                text=t, bg=bg, size_hint_y=None, height=62,
                on_press=lambda b, n=i: self.press(n)))
        scroll = ScrollView()
        scroll.add_widget(box)
        root.add_widget(scroll)
        root.add_widget(Label(text="Duka App  •  Yakozwe na Eneth & Iyvan",
                              color=(0.6, 0.65, 0.75, 1),
                              size_hint_y=None, height=28))
        return root

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.d, f)

    def find(self, name):
        for k in self.d["items"]:
            if k.lower() == name.strip().lower():
                return k
        return None

    def show_photo(self, name):
        p = self.d["items"].get(name, {}).get("photo", "")
        self.photo.source = p if p and os.path.exists(p) else ""
        self.photo.height = 150 if self.photo.source else 10
        self.photo.reload()

    def show_item(self, name):
        i = self.d["items"][name]
        warn = "  STOCK NKE!" if i["stock"] <= 5 else ""
        return (f"{name} [{i['category']}]: {num(i['stock'])} {i['unit']} - "
                f"{num(i['price'])} RWF/{i['unit']}{warn}")

    def choose_photo(self, name):
        self.photo_item = name
        start = "/sdcard/DCIM" if os.path.exists("/sdcard/DCIM") else "/sdcard"
        chooser = FileChooserListView(path=start, filters=["*.jpg", "*.jpeg", "*.png"])
        layout = BoxLayout(orientation="vertical", spacing=8, padding=8)
        layout.add_widget(chooser)
        popup = Popup(title=f"Hitamo ifoto ya {name}", content=layout,
                      size_hint=(0.95, 0.9))
        def pick(b):
            if chooser.selection:
                self.d["items"][self.photo_item]["photo"] = chooser.selection[0]
                self.save()
                self.show_photo(self.photo_item)
                self.info.text = "Ifoto yashyizweho:\n" + self.show_item(self.photo_item)
            popup.dismiss()
        layout.add_widget(NiceButton(text="SHYIRAHO IYI FOTO", bg=(1, 0.55, 0, 1),
                                     size_hint_y=None, height=58, on_press=pick))
        popup.open()

    def press(self, n):
        self.mode = n
        items = self.d["items"]
        if n == 1:
            if not items:
                self.info.text = "Nta gicuruzwa kirimo.\nKanda 4 wongereho."
            else:
                value = sum(i["stock"] * i["cost"] for i in items.values())
                self.info.text = "\n".join(self.show_item(k) for k in items)
                self.info.text += f"\nAgaciro ka stock: {num(value)} RWF"
                self.show_photo(list(items)[0])
        elif n == 2:
            self.info.text = "Andika: Izina,Umubare\nUrugero: Umuceri,2.5\nIdeni: Telephone,1,Jean"
        elif n == 3:
            self.info.text = (f"Yinjiye: {num(self.d['sales'])} RWF\n"
                              f"Yasohotse: {num(self.d['expenses'])} RWF\n"
                              f"Asigaye: {num(self.d['sales']-self.d['expenses'])} RWF\n"
                              f"Inyungu: {num(self.d['profit'])} RWF\n"
                              f"Amadeni: {num(sum(self.d['debts'].values()))} RWF")
        elif n == 4:
            self.info.text = ("Izina,Icyiciro,Igipimo,Stock,Ikiguzi,Igiciro\n"
                              "Umuceri,Ibiryo,kg,15,1200,1800\n"
                              "Samsung A15,Telephone,piece,5,90000,110000\n"
                              "Toyota Corolla,Imodoka,piece,1,8000000,9000000")
        elif n == 5:
            self.info.text = "Andika: Izina,Umubare\nUrugero: Umuceri,10"
        elif n == 6:
            self.info.text = "\n".join(f"{k}: {num(v)} RWF" for k, v in self.d["debts"].items()) or "Nta deni"
        elif n == 7:
            self.info.text = "Andika: Umuguzi,Amafaranga\nUrugero: Jean,50000"
        elif n == 8:
            self.info.text = "\n".join(self.d["history"][-12:]) or "Nta mateka"
        elif n == 9:
            self.info.text = "Andika izina cyangwa icyiciro\nUrugero: Telephone"
        elif n == 10:
            self.info.text = "Andika: Izina,Ikiguzi,Igiciro\nUrugero: Umuceri,1300,1900"
        elif n == 11:
            self.info.text = "Andika: Amafaranga,Impamvu\nUrugero: 2000,Ubukode"
        elif n == 12:
            self.info.text = "Andika izina ry'igicuruzwa ushaka gusiba"
        elif n == 13:
            self.info.text = "Andika YEGO gutangira umunsi mushya"
        elif n == 14:
            self.info.text = "Andika izina ry'igicuruzwa\nUrugero: Samsung A15\nHanyuma ukande EMEZA, uhitemo ifoto"
        elif n == 15:
            self.stop()

    def confirm(self, b):
        text = self.inp.text.strip()
        self.inp.text = ""
        try:
            p = [x.strip() for x in text.split(",")]
            if self.mode == 2:
                name = self.find(p[0]); qty = float(p[1])
                if not name or self.d["items"][name]["stock"] < qty:
                    self.info.text = "Ntibibonetse cyangwa stock ntihagije"; return
                i = self.d["items"][name]
                i["stock"] -= qty
                total = i["price"] * qty
                self.d["profit"] += (i["price"] - i["cost"]) * qty
                now = datetime.now().strftime("%d/%m %H:%M")
                self.show_photo(name)
                if len(p) > 2 and p[2]:
                    self.d["debts"][p[2]] = self.d["debts"].get(p[2], 0) + total
                    self.d["history"].append(f"{now} IDENI {p[2]}: {num(qty)} {i['unit']} {name} = {num(total)} RWF")
                    self.info.text = f"Ideni rya {p[2]}: {num(total)} RWF\nHasigaye: {num(i['stock'])} {i['unit']}"
                else:
                    self.d["sales"] += total
                    self.d["history"].append(f"{now}: {num(qty)} {i['unit']} {name} = {num(total)} RWF")
                    self.info.text = f"Wagurishije {num(qty)} {i['unit']} {name}\n= {num(total)} RWF\nHasigaye: {num(i['stock'])} {i['unit']}"
            elif self.mode == 4:
                self.d["items"][p[0]] = {"category": p[1], "unit": p[2],
                    "stock": float(p[3]), "cost": float(p[4]),
                    "price": float(p[5]), "photo": ""}
                self.save()
                self.info.text = "Byongeweho:\n" + self.show_item(p[0])
                self.choose_photo(p[0])
                return
            elif self.mode == 5:
                name = self.find(p[0])
                if not name:
                    self.info.text = "Ntibibonetse"; return
                self.d["items"][name]["stock"] += float(p[1])
                self.show_photo(name)
                self.info.text = self.show_item(name)
            elif self.mode == 7:
                if p[0] not in self.d["debts"]:
                    self.info.text = "Uwo muguzi nta deni afite"; return
                amount = float(p[1])
                self.d["debts"][p[0]] -= amount
                self.d["sales"] += amount
                if self.d["debts"][p[0]] <= 0:
                    del self.d["debts"][p[0]]
                self.d["history"].append(f"{datetime.now():%d/%m %H:%M} YISHYUYE {p[0]}: {num(amount)} RWF")
                self.info.text = f"{p[0]} yishyuye {num(amount)} RWF"
            elif self.mode == 9:
                found = [k for k, i in self.d["items"].items()
                         if text.lower() in k.lower() or text.lower() in i["category"].lower()]
                self.info.text = "\n".join(self.show_item(k) for k in found) or "Ntibibonetse"
                if found:
                    self.show_photo(found[0])
            elif self.mode == 10:
                name = self.find(p[0])
                if not name:
                    self.info.text = "Ntibibonetse"; return
                self.d["items"][name]["cost"] = float(p[1])
                self.d["items"][name]["price"] = float(p[2])
                self.show_photo(name)
                self.info.text = self.show_item(name)
            elif self.mode == 11:
                amount = float(p[0]); reason = p[1] if len(p) > 1 else ""
                self.d["expenses"] += amount
                self.d["history"].append(f"{datetime.now():%d/%m %H:%M} YASOHOTSE: {num(amount)} RWF {reason}")
                self.info.text = f"Yasohotse {num(amount)} RWF: {reason}"
            elif self.mode == 12:
                name = self.find(text)
                if not name:
                    self.info.text = "Ntibibonetse"; return
                del self.d["items"][name]
                self.photo.source = ""
                self.info.text = f"{name} yasibwe"
            elif self.mode == 13:
                if text.upper() != "YEGO":
                    self.info.text = "Byahagaritswe"; return
                self.d["sales"] = self.d["profit"] = self.d["expenses"] = 0
                self.d["history"] = []
                self.info.text = "Umunsi mushya watangiye"
            elif self.mode == 14:
                name = self.find(text)
                if not name:
                    self.info.text = "Ntibibonetse, banza ukiongereho kuri 4"; return
                self.choose_photo(name)
                return
            else:
                return
            self.save()
        except Exception:
            self.info.text = "Wanditse nabi, reba urugero wongere ugerageze"

Duka().run()