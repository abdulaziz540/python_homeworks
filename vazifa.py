# -*- coding: utf-8 -*-
"""
Created on Wed Jul 15 19:10:44 2026

@author: HP PC
"""
# 1.

# ism = input("Ismingizni kiriting: ")
# if ism == "Ali":
#     print("Xush kelibsiz Ali")
# else:
#     print("Salom")



# 2.

# matn = input('Matnni kiriting: ')
# if matn == "python":
#     print("Tog'ri")
# else:
#     print("Noto'g'ri")


# 3.

# parol = input("Parolni kiriting: ")
# if parol == "admin123":
#     print("Siz tizimga kirdingiz")
# else:
#     print("Xato xabar")



# 4. 

# matn = input("Matnni kiriting: ")
# if matn.startswith("salom"):
#     print("Salomlashuv aniqlandi")
# else:
#     print("Boshqa matn")



# 5. 

# matn = input("Matnni kiriting: ")
# if matn.endswith("!"):
#     print("Undov bor")
# else:
#     print("Undov yo'q")



# 6.

# matn = input("Matnni kiriting: ")
# if "python" in matn:
#     print("Topildi")



# 7.

# matn = input("Matnni kiriting: ")
# if "@" in matn:
#     print("E-mail bo'lishi mumkin")



# 8.

# matn = input("Matnni kiriting: ")
# if matn in matn.lower():
#     print("Kichik harflar")
# else:
#     print("Faqat kichik harflar mumkin")



# 9. 

# matn = input('matnni kiriting: ')
# if matn in matn.upper():
#     print("Katta harflar")
# else:
#     print("faqat katta harflar mumkin")



# 10.

# matn = input('Matnni kiriting: ')

# print(matn.strip())



# 11.

# ism = input("Ismni kiriting: ")
# if ism == "Ali" or "Vali":
#     print("Ruxsat berildi")



# 12.

# parol = input("Parolini kiriting: ")
# login = input("Loginingizni kiriritng: ")
# if parol == "python" and login == "admin":
#     print("Tizimga kirildi")
# else:
#     print("Kiritilganlarni tekshiring")



# 13. 

# matn = input("Matnni kiriting: ")
# if "python" in matn.lower() or "java" in matn.lower():
#     print("topildi")
# else:
#     print("no find")



# 14.

# matn = input("Matnni kiritingt: ")
# if matn == "salom":
#     print("salom")
# elif matn == "xayr":
#     print("xayr")
# else:
#     print("Noma'lum buyruq")
    



# 15. !!!!!

# matn = input("Matnni kiriting: ")
# if matn == "qizil" or "yashil" or "ko'k":
#     print("mos xabar")
# else:
#     print("mos xabar emas")



# 16. 

# matn = input("Matnni kiriting: ")
# if matn == "":
#     print("Hech narsa kiritilmadi")
    
    
    
 # 17.
# matn = input("Matn kiriting: ")
# if not matn:
#     print("Hech narsa kiritilnmadi")




# 18.

# matn = input("Matnni kiriting: ")
# if " " in matn:
#     print("Bir nechta so'z")
    



# 19. 

# matn = input("Matnni kiriting: ")
# if "https" in matn:
#     print("Havola topildi")



# 20. 

# matn = input("Matnni kiriting: ")
# if matn.endswith("uz"):
#     print("O'zbekcha domen")



# 21.

# matn = input("Matnni kiriting: ")
# if "python" in matn:
#     print("Topildi")



# 22.

# royxat = input("Biror narsani kiriting: ")
# if "olma" in royxat:
#     print("Meva bor")



# 23. 

# royxat =  ["user", "guest", "root", "player"]

# if "admin" not in royxat:
#     print("Topilmadi")
    
    
    
# 24.

# royxat = ["ali", "vali", "kamol", "jamol"]
# if royxat[0] == "ali":
#     print("Birinchisi ali")



# 25. 

# royxat = ["kirish", "qochish", "chiqish"]
# if royxat[-1] == "chiqish":
#     print("dastur yakunlandi")



# 26. 
#royxat = ["python", "django", "html", "css"]
# if "python" in royxat and "django" in royxat:
#     print("Backend")



# 27.
# royxat = ["python", "django", "html", "css"]
# if "html" in royxat and "css" in royxat:
#     print("fronted")



# 28. 

# royxat = []
# if royxat == []:
#     print("Ro'yxat bo'sh")



# 29.

# royxat = ["user", "root", "admin", "player"]
# if "admin" in royxat:
#     royxat.remove("admin")
#     print(royxat)



# 30.

# royxat = ["django", "html", "css"]
# if "python" not in royxat:
#     royxat.append("python")
#     print(royxat)



# 31.
# royxat = ["python", "django", "html", "css"]
# royxat = [i.lower() for i in royxat]
# print(royxat)



# 32.

# royxat = ["python", "html", "css"]
# for i in range(len(royxat)):
#     if royxat[i] == "python":
#         royxat[i] = "Python"
# print(royxat)



# 33. 

# royxat = ["html", "css", "js"]
# if "css" in royxat:
#     print("Frontend mavjud")
# else:
#     print("Frontend topilmadi")




# 34.

# royxat = ["css", "python", "html"]
# royxat.sort()
# print(royxat)



# 35.

# royxat = ["python", "html", "python", "css"]
# while "python" in royxat:
#     royxat.remove("python")
# print(royxat)



# 36. 


# royxat = ["css", "python", "html"]
# royxat.sort()
# print(royxat)



# 37. 

# royxat = ["python", "html", "css"]
# print(royxat[::-1])



# 38.

# royxat = ["admin", "user", "guest", "root"]
# if "admin" in royxat and "user" in royxat:
#     print("Ikkala rol ham mavjud")



# 39.

# royxat = ["linux", "python"]
# if "linux" in royxat:
#     print("Linux topildi")
# elif "windows" in royxat:
#     print("Windows topildi")
# else:
#     print("Hech biri topilmadi")




# 40.

# royxat = ["python", "html", "css"]
# print(", ".join(royxat))



# 41.

# ism = input("Ism: ")
# parol = input("Parol: ")
# if ism == "Ali" and parol == "12345":
#     print("Muvaffaqiyatli kirildi")



# 42.

# email = input("Email: ")
# if "@" in email and "." in email:
#     print("To'g'ri email")




# 43.

# matn = input("Matn: ").lower()
# if "python" in matn:
#     print("Python topildi")
# elif "java" in matn:
#     print("Java topildi")
# else:
#     print("Hech biri topilmadi")




# 44.

# matn = input("Matn: ")
# if matn == "admin" or matn == "root":
#     print("Administrator")



# 45.

# royxat = ["kitob", "daftar"]
# if "kitob" in royxat:
#     print("Kutubxona elementi topildi")



# 46. 

# royxat = ["telefon", "sichqoncha"]
# if "telefon" in royxat:
#     print("Qurilma mavjud")
# elif "noutbuk" in royxat:
#     print("Kompyuter mavjud")
# else:
#     print("Qurilma topilmadi")




# 47.

# matn = input("Matn: ")
# print(matn.replace(" ", "_"))



# 48.

# matn = input("Matn: ")
# print(matn.replace("a", "*"))




# 49. 
# royxat = ["python", "django", "html"]
# royxat = [i.capitalize() for i in royxat]
# print(royxat)



 # 50. 
 
# buyruq = input("Buyruq: ")
# if buyruq == "chiqish":
#     print("Dastur tugadi")
# elif buyruq == "yordam":
#     print("Yordam menyusi ochildi")
# else:
#     print("Buyruq bajarilmadi")

