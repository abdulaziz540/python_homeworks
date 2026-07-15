# -*- coding: utf-8 -*-
"""
Created on Wed Jul  8 18:24:20 2026

@author: HP PC
"""
# 1
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
# yigindi = 0
# for son in sonlar:
#   yigindi += son

# print("yig'indi:", yigindi)



# # 2
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]

# print(max(sonlar))
# print(min(sonlar))



# # 3
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]

# for son in sonlar:
#    print(son**2)
    
    
    
    
#   # 4  
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
# for son in sonlar:
#    if son > 0:
#        print(son)




# # 5
# sonlar = [5,3,2,8,10]
# for son in sonlar:
#   print(abs(son))
   



# # 6
# a = [1,2,3]
# b = [4,5,6]
# for i in range(len(a)):
#    print(a[i] + b[i])




# # 7
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
# for son in sonlar:
#   print(str(son))



# # 8
# matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
# sozlar = matn.split()
# print(len(sozlar))



# # 9
# matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
# print(matn.upper())



# # 10
# matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
# print(matn.replace(" ", ""))



# # 11
# matn = "1,3,33,56,24,765,34,455,8,4,2,5,7,8"
# print(matn.isdigit())



# # 12
# matn = "1,3,33,56,24,765,34,455,8,4,2,5,7,8"
# print(matn.isdigit())

# # 13
# sozlar = ["Men", "hozirda", "kiberxavfsizlik", "kursida", "oqiyapman"]
# print(" ".join(sozlar))



# # 14
# sonlar = [1,2,3,3,4,5,6,6,5,7,2,1,8,7,8,9]
# print(list(set(sonlar)))




# # 15
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
# for son in sonlar:
#    print(son*2)



# # 16
# matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
# sanoq = 0
# for harf in matn.lower():
#    if harf in "aeiou":
#        sanoq +=1
# print(sanoq)



# # 17
# sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
# natija = []
# for son in sonlar:
#     natija.append(float(son))
#     print(natija)



# # 18
# # sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
# # for son in sonlar[::-1]:
# #    print(son)



# # 19
# # matn1 = "Men hozirda kiberxavfsizlik kursida o'qiyapman"
# # matn2 = "Men IT web dasturlash o'rganyapman"
# # for harf in set(matn1):
# #    if harf in matn2:
# #        print(harf)














# if else elif




# baho = int(input("o'quvchining bahosini kiriting :"))
# if baho == 0:
#     print("bo o'quvchini o'zlatirishin o'ta yomon")
# elif 0< baho <=36:
#     print("o'zlashtirishini to'g'irlash kerak")
# elif 36< baho <=55:
#     print("bu o'quvchini ustida ko'proq ishlash kerak")
# elif 55< baho <=70:
#     print("oylik baho qo'ysa bo'ladi")
# elif 70< baho <=85:
#     print("bu o'quvchi o'zini ustida ishlar ekan")
# elif 85< baho <=100:
#     print("bu o'quvchiga gap bo'lishi mumkin emas")
# else:
#     print("tariflashga til ojiz")




# d = int(input("Dollarda kiriting: "))
# uzs = d*12000
# if 0 < uzs <= 10000000:
#     soliq = uzs * 12 / 100
#     qoladi = uzs - soliq
#     print(f"Soliq summasi: {soliq} so'm")
#     print(f"Qolgan summa: {qoladi} so'm")

# d = int(input("Dollarda kiriting: "))
# uzs = d*12000
# if 0 < uzs <= 50000000:
#     soliq = uzs * 24 / 100
#     qoladi = uzs - soliq
#     print(f"Soliq summasi: {soliq} so'm")
#     print(f"Qolgan summa: {qoladi} so'm")

# d = int(input("Dollarda kiriting: "))
# uzs = d*12000
# if 0 < uzs <= 500000000:
#     soliq = uzs * 28/ 100
#     qoladi = uzs - soliq
#     print(f"Soliq summasi: {soliq} so'm")
#     print(f"Qolgan summa: {qoladi} so'm")

# d = int(input("Dollarda kiriting: "))
# uzs = d*12000
# if 0 < uzs <= 10000000000:
#     soliq = uzs * 38 / 100
#     qoladi = uzs - soliq
#     print(f"Soliq summasi: {soliq} so'm")
#     print(f"Qolgan summa: {qoladi} so'm")

# d = int(input("Dollarda kiriting: "))
# uzs = d*12000
# if 0 < uzs <= 10000000000:
#     soliq = uzs * 44 / 100
#     qoladi = uzs - soliq
#     print(f"Soliq summasi: {soliq} so'm")
#     print(f"Qolgan summa: {qoladi} so'm")






# UY ISHI
# 1. 

# son = float(input("Sonni kiriting: "))


# if son > 0:
#     print("Son musbat")
# elif son >0:
#     print("Son manfiy")
# else:
#     print("Son nolga teng")



# # 2.
# son = int(input("Sonni kiriting: "))

# if son % 2 == 0:
#     print("Son juft")
# else:
#     print("Son toq")




# # 3.
# yosh = int(input("Yoshingizni kiriting: "))

# if 0 < yosh <= 12:
#     print("Bu hali bola")
# elif 12 < yosh <= 19:
#     print("Demak siz o'smirsiz")
# elif 19 < yosh <= 64:
#     print("Siz katta ekansiz")
# elif 64< yosh <=100:
#     print("Afsuski siz qariya ekansiz")
# else:
#     print("Noto'g'ri yosh kiritildi")





# # 4.
# ball = int(input("Ballni kiriting (0-100): "))

# if 89 <= ball <= 100:
#     print("A'lo")
# elif 69 <= ball <= 89:
#     print("Yaxshi")
# elif 49 <= ball <= 69:
#     print("Qoniqarli")
# elif 0 <= ball <= 49:
#     print("Qoniqarsiz")
# else:
#     print("Noto'g'ri ball kiritildi (0-100 atrofida bo'lisi shart')")





# # 5.
# son1 = float(input("Birinchi sonni kiriting: "))
# son2 = float(input("Ikkinchi sonni kiriting: "))
# son3 = float(input("Uchinchi sonni kiriting: "))

# if son1 >= son2 and son1 >= son3:
#     eng_katta = son1
# elif son2 >= son1 and son2 >= son3:
#     eng_katta = son2
# else:
#     eng_katta = son3

# print(f"Eng katta son: {eng_katta}")



# #  AI yordamida qildim buni 
# # 6.

# yil = int(input("Yilni kiriting: "))

# if (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0):
#     print("Kabisa yili")
# else:
#     print("Kabisa yili emas")
  



# # 7.
# parol = input("Parolni kiriting: ")

# if parol == "091099":
#     print("Xush kelibsiz")
# else:
#     print("Noto'g'ri parol kiritdingiz: ")





# # 8.
# kun = int(input("Tanlagan Hafta kuningizni raqamda kiriting(1-7): "))
# if kun == 1:
#     print("Dushanba")
# elif kun == 2:
#     print("Seshanba")
# elif kun == 3:
#     print("Chorshanba")
# elif kun == 4:
#     print("Payshanba")
# elif kun == 5:
#     print("Juma")
# elif kun == 6:
#     print("Shanba")
# elif kun == 7:
#     print("Yakshanba")
# else:
#     print("noto'g'ri raqam kkiritdingiz siz faqat (1-7) raqam tanlash huquqiga egasiz")





# # 9.
# harorat = int(input("Haroratni kiriting: "))
# if harorat >= 30:
#     print("Issiq yengil kiyin")
# elif harorat >= 20:
#     print("O'rtacha, yaxshi ob-havo")
# elif harorat >= 10:
#     print("Salqin ko'ylak")
# elif harorat >= 0:
#     print("Sovuq, issiq kiyin")
# else:
#     print("Juda sovuq, chiqma")




# # 10.
# yosh = int(input("Yoshingizni kiriting; "))
# ish = input("Ishlaysizmi? (ha yoki yo'q): ")
# if yosh >=18 and ish == "ha" :
#     print("Ishchi")
# elif yosh >=18 and ish == "yo'q" :
#     print("Talabamisiz yoki ishsiz?")
# else:
#     print("Maktab o'quvchisi")




# # 11.
# a = float(input("1-sonni kiriting: "))
# b = float(input("2-sonni kiriting: "))
# amal = input("amalni kiriting (+, -, *, /,): ")
# if amal =="+":
#     print(a+b)
# elif amal == "-":
#     print(a-b)
# elif amal == "*":
#     print(a*b)
# elif amal == "/":
#     print(a/b)
#     if b !=0:
#         print(a/b)
#     else:
#         print("0 ga bo'lsa bo'lmaydi!")
#         print("Noto'g'ri amal kiritdingiz")






# # 12.
# oy = int(input("Tanlagan oyingiz raqamini kiriting (0-12): "))
# if oy ==1:
#     print("Yanvar - 31 kun")
# elif oy ==2:
#     print("Fevral - 28 kun")
# elif oy ==3:
#     print("Mart - 31 kun")
# elif oy ==4:
#     print("Aprel - 30 kun")
# elif oy ==5:
#     print("May - 31 kun")
# elif oy ==6:
#     print("Iyun - 30 kun")
# elif oy ==7:
#     print("Iyul - 31 kun")
# elif oy ==8:
#     print("Avgust - 31 kun")
# elif oy==9:
#     print("Sentabr - 30 kun")
# elif oy==10:
#     print("Oktabr - 31 kun")
# elif oy==11:
#     print("Noyabr - 30 kun")
# elif oy==12:
#     print("Dekabr - 31 kun")
# else:
#     print("Mavjud bo'lmagan oy!")






# # 13.
# a = int(input("1-tomonni kiriting: "))
# b = int(input("2-tomonni kiriting: "))
# if a==b:
#     print("Kvadrat")
# else:
#     print("To'rtburchak")






# # 14.
# rang = input("Rangni kiriting (qizil, yashil, ko'k): ")
# if rang == "qizil":
#     print("To'xta")
# elif rang == "yashil":
#     print("Yur")
# elif rang == "ko'k":
#     print("Kut")
# else:
#     print("No'to'g'ri rang kiritdizgiz")






# # 15.
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))

# print("Eng kichigi:", min(a, b, c))
# print("Eng kattasi:", max(a, b, c))





# # 16.
# d = int(input("Daromadni kiriting: "))

# if d <= 10000:
#     soliq = 0
# elif d <= 50000:
#     soliq = d*0.20
#     print("Soliq:", soliq)





# # 17.
# son = int(input("Sonni kiriting: "))
# if son % 3 == 0 and son % 5 == 0:
#     print("FizzBuzz")
# elif son % 3 == 0:
#     print("Fizz")
# elif son % 5 == 0: 
#     print("Buzz")
# else:
#     print(son)





#  # 18.
# karta = input("Karta raqamini kiriting: ")

# if karta[0] == "4":
#     print("Visa")
# elif karta[0] == "5":
#     print("Master Card")
# elif karta[0] == "3":
#     print("American Express") 
# else:
#     print("Noma'lum karta turi")
    
    
    
    
    
# # 19.
# soat = int(input("soatni kiriting (0-24): "))

# if 5<= soat <= 11:
#     print("Eratalab")
# elif 12<= soat <= 17:
#     print("Kun")
# elif 18 <= soat <= 21:
#     print("Kechqurun")
# elif (22 <= soat <= 23) or (0 <= soat <= 4):
#     print("Tun")
# else:
#     print("Noto'gri format kiritdingiz")







# # 20.
# a = int(input("1-fan bahosi: "))
# b = int(input("2-fan bahosi: "))
# c = int(input("3-fan bahosi: "))

# orta = (a+ b+ c) / 3

# if orta >= 90:
#     print("Alo")
# elif orta >= 70:
#     print("Yaxshi")
# elif orta >= 50:
#     print("Qoniqarli")
# else:
#     print("Qoniqarsiz")











# if davomi


# son = int(input("sonni kiriting: "))

# if son % 3 ==0 and son % 5 == 0:
#     print("ha")
# else:
#     print("yo'q")
    
    
# matn = input("Matnni kiriting: ")
# if matn.count(" ") ==5 and "a" in matn:
#     print(matn)
# else:
#     print("yo'q")


# soz = input("sozni kiriting: ")
# if len(soz) > 10 and soz.count("a") == 2:
#     print("Bu biz qidirgan so'z")
# else:
#     print("Bu u so'z emas")
    



# soz = input("so'zni kiriting: ")
# if  ("a" not in soz and "e" not in soz and "i" not in soz and "o" not in soz and "u" not in soz and "o'" not in soz):
#     print("Bu zo'r soz")
# else:
#     print("qat'iyan ta'qilanadi")



# matn = input("Matnni kiriting: ")

# if len(matn.split()) >5 and matn[-1] not in "aeiou":
#     print("Salom")
    


# soz = input("So'zni kiriting: ")
# if soz.isdigit():
#     print("To'liq raqam")
# elif soz.isspace():
#     print("To'liq bo'sh joy")
# elif soz.isalpha():
#     print("To'liq harf")
# else:
#     print("Aralash")






# uy ishi


# 1.
# royxat = [3, 7, 1, 9, 4]
# oxirgi = royxat[-1]
# print(oxirgi)

# if oxirgi >5:
#     print("katta")
# else:
#     print("kichik")
    



# 2.
# royxat = [10, 20, 30, 40, 50]
# yangi = royxat[:3]

# if len(yangi) == 3:
#     print(yangi)





# 3.
# royxat = [5, 12, 8, 3, 20]
# kattasi = max(royxat)
# print(kattasi)

# if kattasi > 10:
#     print("katta")
# else:
#     print("kichik")




# 4.
# royxat = [1, 2, 3, 4, 5]
# yigindi = sum(royxat)

# if yigindi >15:
#     print("katta")
# else:
#     print("kichik")




# 5. 
# royxat = [-3, 5, -1, 8, -7, 2]
# musbat = 0

# for i in royxat:
#     if i > 0:
#         musbat +=1
        
# print(musbat)
# if musbat > 3:
#     print("ko'p")
# else:
#     print("kam")
    



# 6.
# matn = "salom"
# natija = matn[0] + matn[-1]
# print(natija)
# if natija == "sm":
#     print("topildi")
# else:
#     print("topilmadi")
    
    
    
    
# 7.
# matn = "apple"
# yangi = matn.replace("p", "b")
# print(yangi)
# if "b" in yangi:
#     print("bor")
# else:
#     print("yo'q")




# 8.
# matn = "hello"
# teskari = matn[::-1]
# print(teskari)
# if teskari == matn:
#     print("palindrom")
# else:
#     print("emas")
    
    
    

# 9. 
# matn = "python"
# uzunlik = len(matn)
# print(uzunlik)
# if uzunlik > 6:
#     print("uzun")
# else:
#     print("qisqa")
    
    
    
    
# 10.
# matn = "  hello world  "
# yangi = matn.strip()
# print(yangi)

# if yangi == "hello world":
#     print("to'g'ri")
# else:
#     print("noto'g'ri")



# 11.
# son = 7
# if son % 2 == 0:
#     print("juft")
# else:
#     print("toq")



# 12.
# son = 245
# yigindi = 0

# for i in str(son):
#     yigindi += int(i)
#     print(yigindi)
    
# if yigindi > 10:
#     print("katta")
# else:
#     print("kichik")




# 13.
# son = -5

# if son > 0:
#     print("musbat")
# elif son < 0:
#     print("manfiy")
# else:
#     print("nol")




# 14.
# son = 6 
# kvadrat = son **2
# print(kvadrat)

# if kvadrat == 36:
#     print("to'g'ri")
# else:
#     print("noto'g'ri")
    



# 15.
# son = 10
# qoldiq = son % 3
# print(qoldiq)

# if qoldiq == 0:
#     print("bo'linadi")
# else:
#     print("bo'linmaydi")




# 16.
# royxat = [4, 8, 6, 2]
# orta = sum(royxat) / len(royxat)
# print(orta)

# if orta > 5:
#     print("yuqori")
# else:
#     print("past")
    
    
    
    
# 17.
# matn = "abc123xyz"
# raqamlar = ""

# for i in matn:
#     if i.isdigit():
#         raqamlar +=i
# print(raqamlar)

# if len(raqamlar) ==3:
#     print("to'g'ri")
# else:
#     print("noto'g'ri")




# 18.
# royxat = ["bir", "ikki", "uch"]
# matn = "".join(royxat)
# print(matn)

# if len(matn) > 10:
#     print("uzun")
# else:
#     print("qisqa")
    
    
    
    
# 19.
# royxat = [9, 3, 7, 1, 5]
# royxat.sort()
# print(royxat)

# if royxat[0] == 1:
#     print("to'g'ri")
# else:
#      print("noto'g'ri")




# 20.
# son = 4827
# xonalar = len(str(son))

# if xonalar == 4:
#     print("to'rt xonali")
# else:
#     print("boshqa")






# password = input("Please enter your password: ")

# if password == "990899":
#     print("Correct")
# else:
#     print("It's wrong")
#     exit()

# name = input("Please enter your name: ")
# surname = input("Please enter your surname: ")

# if name.lower() == "abdulaziz":
#     print("Correct")
# elif surname.lower() == "yuldashev":
#     print("Correct")
# elif name.lower() == "james" or name.lower() == "lucy":
#     print("See you again bro")
# else:
#     print("Error user!!!!!!!!!!!!!!!!!")