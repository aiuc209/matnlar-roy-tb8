class Matn:
    def __init__(self, matn):
        self.matn = matn

    def tur(self):
        sozlar = self.matn.split()
        if len(sozlar) <= 5:
            return "Qisqa matn"
        elif len(sozlar) <= 10:
            return "O‘rta matn"
        else:
            return "Uzun matn"

matnlar = ["Salom", "Salom dunyo", "Salom dunyo bu mening ilk dasturim", "Salom dunyo bu mening ilk dasturim va men uni yaxshi ko'raman"]
for matn in matnlar:
    m = Matn(matn)
    print(f"Matn: {matn}, Tur: {m.tur()}")
