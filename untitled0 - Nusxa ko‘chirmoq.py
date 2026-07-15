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

# son = float(input("Sonni kiriting: "))



# 1
# if son > 0:
#     print("Son musbat")
# elif son >0:
#     print("Son manfiy")
# else:
#     print("Son nolga teng")



# 2
# son = int(input("Sonni kiriting: "))

# if son % 2 == 0:
#     print("Son juft")
# else:
#     print("Son toq")




# 3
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





# 4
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





# 5
son1 = float(input("Birinchi sonni kiriting: "))
son2 = float(input("Ikkinchi sonni kiriting: "))
son3 = float(input("Uchinchi sonni kiriting: "))

if son1 >= son2 and son1 >= son3:
    eng_katta = son1
elif son2 >= son1 and son2 >= son3:
    eng_katta = son2
else:
    eng_katta = son3

print(f"Eng katta son: {eng_katta}")