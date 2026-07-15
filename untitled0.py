# -*- coding: utf-8 -*-
"""
Created on Wed Jul  8 18:24:20 2026

@author: HP PC
"""
# 1
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
yigindi = 0
for son in sonlar:
  yigindi += son

print("yig'indi:", yigindi)



# 2
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]

print(max(sonlar))
print(min(sonlar))



# 3
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]

for son in sonlar:
   print(son**2)
    
    
    
    
  # 4  
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
for son in sonlar:
   if son > 0:
       print(son)




# 5
sonlar = [5,3,2,8,10]
for son in sonlar:
  print(abs(son))
   



# 6
a = [1,2,3]
b = [4,5,6]
for i in range(len(a)):
   print(a[i] + b[i])




# 7
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
for son in sonlar:
  print(str(son))



# 8
matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
sozlar = matn.split()
print(len(sozlar))



# 9
matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
print(matn.upper())



# 10
matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
print(matn.replace(" ", ""))



# 11
matn = "1,3,33,56,24,765,34,455,8,4,2,5,7,8"
print(matn.isdigit())



# 12
matn = "1,3,33,56,24,765,34,455,8,4,2,5,7,8"
print(matn.isdigit())

# 13
sozlar = ["Men", "hozirda", "kiberxavfsizlik", "kursida", "oqiyapman"]
print(" ".join(sozlar))



# 14
sonlar = [1,2,3,3,4,5,6,6,5,7,2,1,8,7,8,9]
print(list(set(sonlar)))




# 15
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
for son in sonlar:
   print(son*2)



# 16
matn = "Men hozirda kiberxavfsizlik kursida oqiyapman"
sanoq = 0
for harf in matn.lower():
   if harf in "aeiou":
       sanoq +=1
print(sanoq)



# 17
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
natija = []
for son in sonlar:
    natija.append(float(son))
    print(natija)



# 18
sonlar = [1,3,33,56,24,765,34,455,8,4,2,5,7,8]
for son in sonlar[::-1]:
   print(son)



# 19
matn1 = "Men hozirda kiberxavfsizlik kursida o'qiyapman"
matn2 = "Men IT web dasturlash o'rganyapman"
for harf in set(matn1):
   if harf in matn2:
       print(harf)