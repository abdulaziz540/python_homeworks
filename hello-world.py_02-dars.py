# -*- coding: utf-8 -*-
"""
Created on Sat Jul  4 20:59:44 2026

@author: HP PC
"""
# 14/07/2026
# Dasturlash asoslari
# 07-dars: LIST

# Muallif: Abdulaziz Yuldashev
# web sahifa: https://cyber_security

narxlar = [15000, 32000, 6900, 43000, -43, 23.2] # narxlar ro'yxati (sonlar)
sonlar = ['bir', 'ikki', 3, 4, 5] # sonlar va matnlararalash ro'yxat
ismlar = [] # bo'sh ro'yxat

print("Birinchi meva: ", mevalar[0])
print("ikkinchi meva: ", mevalar[1])

print("birinchi meva"": ", mevalar[0].title())
print("ikkininchi meva"": ", mevalar[0].upper())

narxlar = [15000, 32000, 6900, 43000]
print(narxlar[2] + narxlar [3])

phone_models = ['Samsung', 'iphone', 'vivo', 'redmi', 'lg', 'realme', 'tecno spark',]
print(phone_models[-1])
# elementlar o'zgarishi
narxlar = [15000, 32000, 6900, 43000]
narxlar [0] = 55000 # 1-qiymatni 55000 ga aylantiramiz
narxlar [2] = 14000 # 3-qiymatni 14000 ga aylantiramiz
narxlar [3] = narxlar[3]+ 3000 # 4- qiymatni 3000 aylantiramiz
print(narxlar)



mevalar = ['banan', 'apelsin', 'nok', "anjir"]
mevalar.append("qovun") # mevalarga qovun qo'shamiz
print(mevalar)



cars = ['cadillac', 'tracker', 'supra']
cars.insert(0, 'mercedes') # 1-o'ringa yangi qiymat qo'shamiz
print(cars)
cars.insert(2, 'onix') # 3-o'ringa yangi qiymat qo'shamiz
print(cars)

mevalar = ['banan', 'apelsin', 'nok', 'anjir', 'cacao']
del mevalar[1] 
print(mevalar)

hayvonlar = ["kuala", 'leoppard'', yo\'lbars', 'maymun', ' sher', "kuala"]
hayvonlar.remove("leopard") # Ro'yxatda 2ta kuala bor, ulardan birinchisi
print(hayvonlar)

bozorlik = ["kartoshka", "non", "olma", "pamidor", "bodring"]
mahsulot = bozorlik.pop(3) # Ro'yxatdan "banan" ni sug'urib olamiz
print("Men" +  mahsulot  + "sotib oldim")
print("olinmagan mahsulotlar: ", bozorlik)

# uy vazifasi
# 1-mashq
ismlar = ['jobir', 'asad', 'mahmud']
print(f"Salom {ismlar[0]}, bugun choyxona bormi?")
print(f"{ismlar[1]}, choyxonaga boramizmi?")
print(f"Salom {ismlar[2]}, ishlaring yaxshimi?")

# 2-mashq
sonlar = 22, -4, -2.4, 35, 5.6, 3.5
print(sonlar[2] + sonlar[-1])
print(sonlar[0] * sonlar[-4])
print(sonlar[3] + sonlar[3])
print(sonlar[5] + sonlar[-6])
print(sonlar)

# 3-mashq
t_shaxslar = ["Amir Temur", "Imom Buxoriy"]
_shaxslar = ["Bill Gates", "Elon Musk"]
print(f"Men tarixiy shaxslardan{t_shaxslar.pop()} bilan, " f"Zamonaviy shaxslardan esa{z_shaxslar.pop()} bilan" f"suhbat qilishni istar edim.")

# 4-mashq
friends = []
friends.append('abdulaziz')
friends.append('jalol')
friends.append('kamol')
friends.append('jamol')
friends.append('ayub')
friends.append('yoqub')

friends.append("mirjalol")
friends.remove("abdulaziz")
friends.insert(0,"asror")

mehmonlar = []

mehmonlar.append(friends.pop())
mehmonlar.append(friends.pop())
mehmonlar.append(friends.pop())

print("friends", friends)
print("mehmonlar:", mehmonlar)

# 05/07/2026

# Dasturlash asoslari

# 08-dars: LIST

# Muallif: Abdulaziz Yuldashev

# web sahifa: cyber_security

# Tartiblash
cars = ['Bmw','mercedes benz', 'volvo', 'general motors', 'tesla', 'audi']
cars.sort()
print(cars)

# # # Katta va kichik harf
cars = ['bmw','mercedes benz', 'volvo', 'general motors', 'tesla', 'audi']
ars.sort()
print(cars)

# # SORTED
cars = ['bmw','mercedes benz', 'volvo', 'general motors', 'tesla', 'audi']
cars.sort(reserve=true)
print (cars)

# # SORTED()
mehmonlar = ['Jamshid', 'Obit', 'Fozil', 'Ali', 'Faxriddin', 'Shamsiddin']
print("sorted() qaytargan ro'yxat:", sorted(mehmonlar))
print("Asl ro'yxat o'zgarmas qoldi:", mehmonlar)
print(sorted(mehmonlar,reverse=True))

# # SONLI RO'YXATLAR
ages = [15, 43, 23, 18, 22 ,21, 24]
ages.sort()
print(ages)
print(sorted(ages, reverse=True))
mehmonlar = ['Odil', 'Hamid', 'Temur', 'Avazbek', 'Farruh', 'Shamsiddin']
print("sorted() qaytargan ro'yxat:", sorted(mehmonlar))
print("Asl ro'yxat o'zgarmas qoldi:", mehmonlar)

# RO'YXATNI ORTIDAN BOSHLAB CHIQARISH
fruits = ['peach', 'melon', 'grape', 'cherry', 'pineapple']
fruts.reverse()
print(fruits)

# # RO'YXAT UZNLIGI
fruits = ['peach', 'melon', 'grape', 'cherry', 'pineapple']
print("Elementlar soni:",len(fruits)) # len(fruits) ro'yxat uzunligini qaytaradi

# # RANGE
sonlar = list(range(0,20)) 
print(sonlar)

#  RANGE VA QADAM
juft_sonlar = list(range(0,20,2))
toq_sonlar = list(range(1,20,2))
print("Juft sonlar: ", 'juft_sonlar')
print("Toq sonlar: ", 'toq _sonlar')

# MIN(), MAX(), SUM()
narxlar = [13000, 17500, 45678, 4600, 4900, 9990, 28647]
arzon = min(narxlar)
qimmat = max(narxlar)
jami = sum(narxlar)
print("Eng arzon narx", arzon, ". Eng qimmati ", qimmat, ". jami")

# RO'YXATNI KESISH
cars = ['Bmw','mercedes benz', 'volvo', 'general motors', 'tesla', 'audi']
my_cars = cars[0:3]
print(my_cars)
print(cars[2:5])
print(cars[:4])
print(cars[2:])

# RO'YYXATDAN NUSXA OLISH
sonlar = [1, 2, 3, 4, 5]
sonlar2 = sonlar
sonlar2.append(6)
sonalr2.append(7)
print("Bu sonlar ro'yxati;", sonlar)
print("bu sonlar2 ro'yxati:", sonlar2)

sonlar2 = sonlar[:]
sonlar2.append(6)
sonlar2.append(7)
print("Bu sonlar ro\'yxati:", sonlar)
print("Bu sonlar2 ro'yxati:", sonlar2)

# # TUPLES
tomonlar = (20, 30, 55.2)
print(tomonlar)

toys = ('bus','car','bear','dino','snake','lizard')
print(toys[0])
print(toys[-1])
print(toys[2:5])

toys = ('bus','car','bear','dino','snake','lizard')
toys[3] = 'dragon'

# # TUPLES<->LIST
toys = ('bus','car','bear','dino','snake','lizard')
toys = list(toys)
# # Ro'yxatga o'zgartirish kiritamiz
toys.append('dargon')
toys.remove('bus')
toys[1] = 'mcqueen'
toys = tuple (toys)
print(toys)


# 09-dars: FOR FLOOP
mehmonlar = ['Aziz', 'Obit', 'Sobit', 'Ali', 'Vali']
for mehmon in mehmonlar:
     print("Salom", mehmon)


mehmonlar = ['Aziz', 'Obit', 'Sobit', 'Ali', 'Vali']
for mehmon in mehmonlar:
    print(f"Hurmatli {mehmon}, sizni 21 Avgust kuni nahorga oshga taklif qilamiz")
    print("Hurmat bilan, Palonchiyevlar oilasi\n")

print(mehmonlar)
sonlar = list(range(1,11))
for son in sonlar:
       print(f"{son} ning kvadrati{son**2} ga teng")

sonlar = list(range(11))
sonlar_kvadrati = []
for son in sonlar:
     sonlar_kvadrati.append(son**2)

print(sonlar) 
print(sonlar_kvadrati)


dostlar = []
print("5 ta eng yaqin do'stingiz kim?")
for n in range(5):
    dostlar.append(input(f"{n+1}-do'stingizni ismini kiriting: "))
    print(dostlar)


# 10-dars
if_else 
avtolar = ['audi','bmw','volvo','kia','hyundai']
for avto in avtolar:
     if avto == 'bmw':  
        print(avto.upper()) 
else: # aks holda ... 
       print(avto.title()) 

avtolar = ['audi','bmw','volvo','kia','hyundai']
for avto in avtolar: 
       print(avto.upper()) 
else: # aks holda ... 
        print(avto.title())

ism = 'Ali'
ism.lower() == 'ali'

ism = input('Ismingiz nima?\n>>>') 
if ism.lower() != 'ali': 
    print(f"Uzr, {ism.title()} biz Alini kutayapmiz.") 
else:
print("Salom, Ali")
    
javob = float(input("12x6 nechiga teng?>>>"))
if javob!=72:
    print("Javob xato!")
    
yosh = int(input("Yoshingiz nechida?>>>"))
if yosh>=18:  
    print('Xush kelibsiz!')
else:  #ask holda
    print('Kirish mumkin emas!')
    
    login = input("Yangi login tanlang:")
if len(login)<=5: # login uzunligini tekshiramiz
    print("Login 5 harfdan ko'proq bo'lishi shart!")
    
    yil = int(input("Tug'ilgan yilingizni kiriting:"))
if 2020-yil<18: # foydalanuvchining yoshini hisoblaymiz
    print(f"Yoshingiz {2020-yil}da ekan.")
    print("Kirish mumkin emas!")
else:
    print("Xush kelibsiz!")
    
    yosh = int(input("Yoshingiz nechida?>>>"))
if yosh>65: print("Siz COVID-19 risk guruhida ekansiz")

x, y = 25, 50 # x=25 va y=50
print("x>y") if x>y else print("x<y")