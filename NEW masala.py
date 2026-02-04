# #1-masala
#
# class Transport:
#     def __init__(self, model: str, yil: int) -> None:
#         self.model = model
#         self.yil = yil
#
#     def malumot(self) -> str:
#         return f"Model: {self.model}, Yil: {self.yil}"
#
#
# class Avtomobil(Transport):
#     def __init__(self, model: str, yil: int, yonilgi_turi: str) -> None:
#         super().__init__(model, yil)
#         self.yonilgi_turi = yonilgi_turi
#
#     def malumot(self) -> str:
#         baza = super().malumot()
#         return f"{baza}, Yonilg'i: {self.yonilgi_turi}"
#
#
# class Avtobus(Transport):
#     def __init__(self, model: str, yil: int, orinlar_soni: int) -> None:
#         super().__init__(model, yil)
#         self.orinlar_soni = orinlar_soni
#
#     def malumot(self) -> str:
#         baza = super().malumot()
#         return f"{baza}, O'rinlar: {self.orinlar_soni}"
#
#
# a = Avtomobil("Cobalt", 2022, "benzin")
# print(a.malumot())
#
# b = Avtobus("Isuzu", 2018, 40)
# print(b.malumot())

# #2-masala
#
# class Kitob:
#     def init(self, nom, muallif, yil):
#         self.nom = nom
#         self.muallif = muallif
#         self.yil = yil
#
#     def taqdimot(self):
#         return f"\"{self.nom}\" - {self.muallif} ({self.yil})"
#
# class ElektronKitob(Kitob):
#     def init(self, nom, muallif, yil, fayl_hajmi_mb):
#         super().init(nom, muallif, yil)
#         self.fayl_hajmi_mb = fayl_hajmi_mb
#
#     def taqdimot(self):
#         return super().taqdimot() + f" [Elektron, {self.fayl_hajmi_mb}MB]"
#
# class AudioKitob(Kitob):
#     def init(self, nom, muallif, yil, davomiylik_soat):
#         super().init(nom, muallif, yil)
#         self.davomiylik_soat = davomiylik_soat
#
#     def taqdimot(self):
#         return super().taqdimot() + f" [Audio, {self.davomiylik_soat} soat]"
#
# e = ElektronKitob("Python asoslari", "Ali", 2023)
# print(e.taqdimot())

# #3-masala
# # Asosiy klass
# class Xodim:
#     def init(self, ism, asosiy_maosh):
#         self.ism = ism
#         self.asosiy_maosh = asosiy_maosh
#
#     def oylik(self):
#         return self.asosiy_maosh
#
#     def malumot(self):
#         return f"Ism: {self.ism}, Oylik: {self.oylik()}"
#
# class Oqsoch(Xodim):
#     def init(self, ism, asosiy_maosh, bonus_foiz):
#         super().init(ism, asosiy_maosh)
#         self.bonus_foiz = bonus_foiz
#
#     def oylik(self):
#         bonus = self.asosiy_maosh * self.bonus_foiz / 100
#         return self.asosiy_maosh + bonus
#
# class SoatbayXodim(Xodim):
#     def init(self, ism, soat, soatlik_stavka):
#         self.soat = soat
#         self.soatlik_stavka = soatlik_stavka
#         asosiy_maosh = soat * soatlik_stavka
#         super().init(ism, asosiy_maosh)
#
# o = Oqsoch("Dilshod", 5_000_000, 20)
# s = SoatbayXodim("Aziza", soat=160, soatlik_stavka=50_000)
#
# print(o.malumot())
# print(s.malumot())

# #4-masala
#
# class Mahsulot:
#     def init(self, nom, narx):
#         self.nom = nom
#         self.narx = narx
#
#     def chegirmali_narx(self, foiz):
#         return self.narx - (self.narx * foiz / 100)
#
#
# class Elektronika(Mahsulot):
#     def init(self, nom, narx, kafolat_oy):
#         super().init(nom, narx)
#         self.kafolat_oy = kafolat_oy
#
#     def malumot(self):
#         return f"Nom: {self.nom}, Narx: {self.narx}, Kafolat: {self.kafolat_oy} oy"
#
#
# class OziqOvqat(Mahsulot):
#     def init(self, nom, narx, yaroqlilik_kuni):
#         super().init(nom, narx)
#         self.yaroqlilik_kuni = yaroqlilik_kuni
#
#     def malumot(self):
#         return f"Nom: {self.nom}, Narx: {self.narx}, Yaroqlilik: {self.yaroqlilik_kuni}"
#
# e = Elektronika("Noutbuk", 8_000_000, 24)
# o = OziqOvqat("Sut", 12_000, "2026-12-31")
#
# print(e.malumot())
# print(o.malumot())
# print("Chegirmali narx (10%):", e.chegirmali_narx(10))

# #7-masala
# class Kurs:
#     def __init__(self, nom, davomiylik_hafta, narx):
#         self.nom = nom
#         self.davomiylik_hafta = davomiylik_hafta
#         self.narx = narx
#
#     def malumot(self):
#         return f"Kurs: {self.nom}, Davomiylik: {self.davomiylik_hafta} hafta, Narx: {self.narx}"
#
#
# class OnlaynKurs(Kurs):
#     def __init__(self, nom, davomiylik_hafta, narx, platforma):
#         super().__init__(nom, davomiylik_hafta, narx)
#         self.platforma = platforma
#
#     def malumot(self):
#         m = super().malumot()
#         return f"{m}, Platforma: {self.platforma}"
#
#
# class OfflineKurs(Kurs):
#     def __init__(self, nom, davomiylik_hafta, narx, manzil):
#         super().__init__(nom, davomiylik_hafta, narx)
#         self.manzil = manzil
#
#     def malumot(self):
#         x = super().malumot()
#         return f"{x}, Manzil: {self.manzil}"
#
#
# kurslar = [
#     OnlaynKurs("Python", 12, 1_800_000, "Coursera"),
#     OfflineKurs("Kiberxavfsizlik", 40, 25_000_000, "Toshkent")
# ]
#
# for kurs in kurslar:
#     print(kurs.malumot())

# #9-masala
# from abc import ABC, abstractmethod
# from typing import List
#
#
# class JamoaAzo(ABC):
#     def __init__(self, ism: str) -> None:
#         self.ism = ism
#
#     @abstractmethod
#     def vazifa(self) -> str:
#         """Har bir rol uchun aniq vazifani qaytaradi."""
#         raise NotImplementedError
#
#
# class BackendDasturchi(JamoaAzo):
#     def vazifa(self) -> str:
#         return "API va ma'lumotlar bazasi bilan ishlaydi"
#
#
# class FrontendDasturchi(JamoaAzo):
#     def vazifa(self) -> str:
#         return "UI va foydalanuvchi tajribasini yaratadi"
#
#
# class Tester(JamoaAzo):
#     def vazifa(self) -> str:
#         return "Tizimni test qiladi"
#
#
# def hisobot(azolar: List[JamoaAzo]) -> None:
#     for a in azolar:
#         print(f"Ism: {a.ism}, Vazifa: {a.vazifa()}")
#
#
# # Test
# jamoa = [
#         BackendDasturchi("Marjona"),
#         FrontendDasturchi("Maftuna"),
#         Tester("G'anijon"),
#     ]
#
# hisobot(jamoa)