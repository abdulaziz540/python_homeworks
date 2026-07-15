# -*- coding: utf-8 -*-
"""
Created on Mon Jul 13 19:22:09 2026

@author: HP PC
"""

# 13/07/2026

# Dasturlash asoslari

# Muallif : Yuldashev



# son = -72
# if son <0:
#     print('manfiy son')
# else:
#     print("Musbat son")
    
    
# yosh = int(input("Yoshingizni kiriting: "))
# if yosh <=4:
#     narx = 0
# elif yosh <=12:
#     narx = 5000
# elif yosh <=18:
#    narx = 8000
# else:
#     narx = 10000
#     print(f"Sizga kirish {narx} so'm")
    
    
# kun = input("Bugun nima kun?>>>")
# if kun.lower()== "shanba" or kun.lower()== "yakshanba":
#     print("Bugun dam olish kuni. ")
# else:
#     print("Bugun ish kuni. ")


# kun = input("Bugun qanday kun? ")
# harorat = float(input("Havo harorati qanday? "))

# if (kun.lower()== "yakshanba" or kun.lower()== "shanba") and harorat>=30:
#     print("Chomilishga boramiz!")
# elif (kun.lower()== "yakshanba" or kun.lower()== "shanba")  and harorat<30:
#     print("Uyga ketdik!")



# narx = 15000 # mijoz 15000 so'mga choy oldi
# choy = True # mijoz choy ham oldi
# salat = True # mijoz salat olmadi

# if choy and salat: # agar mijoz choy ham salat ham olgan bo'lsa
#     narx = narx + 10000 # narxga 10000 so'm qo'shamiz
# elif choy or salat: # agar choy yoki salat olgan bo'lsa
#     narx = narx + 5000 # narxga 5000 so'm qo'shamiz
    
# print(f"Jami {narx} so'm") # yakuniy narxni chiqaramiz


# narx = 15000 # mijoz 15 so'mga ovqat oldi
# choy = True
# salat = False
# non = True
# kompot = True
# assorti = False
# # quyidagi har bir shart alohida tekshiradi va bir-biriga bog'liq emas
# if choy:  # agar choy olsa
#     print("Mijoz choy oldi. ")
#     narx = narx + 3000
    
# if salat: # agar salat olsa
#     print("Mijoz salat oldi. ")
#     narx = narx + 5000
    
# if non:  # agar non olsa
#     print("Mijoz non oldi. ")
#     narx = narx + 2000
    
# if kompot:  # agar kompot olsa
#     print("Mijoz kompot oldi. ")
#     narx = narx + 5000
    
# if assorti: # agar assorti olsa
#     print("Mijoz assorti oldi. ")
#     narx = narx + 20000
    
# print(f"Jami {narx} so'm") # yakuniy narxni chiqaramiz



# menu = ['osh', 'qozonkabob', 'shashlik', 'norin', 'somsa']
# ovqat = input('Qanday taom buyurtma berasiz?">>>')
# if ovqat.lower() in menu:
#     print('Buyurtmangiz qabul qilindi. ')
# else:
#     print('Afsuski bizda bunday taom yo\'q')


# menu = ['osh', 'qozonkabob', 'shashlik', 'norin', 'somsa']
# buyurtmalar = ['osh', 'somsa', 'manti', 'shashlik']

# if buyurtmalar:
#     for taom in buyurtmalar:
#         if taom in menu:
#            print(f"Muneda {taom} bor")
# else:
#      print(f"Kechirasiz, menuda  {taom} yo'q")


# amaliyot!!!!!
# 1.
# son = int(input("Juft son kiriting>>>"))
# if son % 2 ==0:
#     print('**Raxmat**')
# else:
#     print("Bu juft son emas.")

# 2.
# yosh = int(input("yoshingizni kiriting>>>"))
# if yosh < 4 or yosh >60:
#     print("Sizga muzetga kirish bepul. ")
# elif yosh <= 18:
#     print("Sizga muzeyga kirish narxi, 5000 so\'m. ")
# else:
#     print("Sizga muzeyga kirish narxi 10000 so\'m. ")


# 3. 
# mahsulotlar = ['un', 'yog', 'guruch', 'olma', 'uzum', 'tarvuz', 'qovun']
# for i in range (1, 6):
#     mahsulot = input("Savatga {i}-mahsulotni qo'shing: ")
#     if mahsulot.lower() in mahsulotlar:
#        print(f"do'konimizda {mahsulot} bor. ")
# else:
#         print(f"Do'konimizda {mahsulot} yo'q. ")


# 4.
# mahsulotlar = ['un', 'yog', 'guruch', 'olma', 'uzum', 'tarvuz', 'qovun']
# bor_mahsulotlar = []
# mavjud_emas = []

# for i in range(1, 6):
#     mahsulot = input("Savatga {i}-mahsulotini qo'shing: ").lower()
    
#     if mahsulot in mahsulotlar:
#         bor_mahsulotlar.append(mahsulot)
#     else:
#         mavjud_emas.append(mahsulot)
#         if len(mavjud_emas) == 0:
#             print("Siz so'ragan mahsulotlarnig hammasi bor. ")
#         else:
#             for mahsulot in mavjud_emas:
#                 print(mahsulot)


# 5. 
foydalanuvchilar = ["ali", "umar", "hasan", "husan", "zafar"]

login = input("Yangi kogin tanlang: ").lower()

if login in foydalanuvchilar:
    print("Login band, yangi login tanglang! ")
else:
    print("Xush kelibsiz! ")
    
    
son = float(input("Istagan soningizni kiritishingiz mumkin: "))

for i in range(2, 11):
    if son % i == 0:
        print(f"{son} soni {i} ga qoldiqsiz bo'linadi")
