# string 
"iwnvinv"
'owirnipwn'
ism = "Ali salom qalesan"
# upper() = hamma harflarni katta qilib berish
print(ism.upper())

print(ism.lower())

# title() - har bir sozni birinchi harfini katta qilib beradi 

print(ism.title())

# capitalize() - birinchi harfni katta qilib beradi 
print(ism.capitalize())

ism = "Ali salom qalesan"

print("ali" - "li")

print(len(ism))

ism = "Ali salom qalesan"

# count() - element sanash

print(ism.count("a"))

# == - tengmi degan shart True False

print("a".upper()=="A")

print("1"==1)

print("a"*2)

password = "123454622"

# salpha() - vazifasi matn toliq harfdan tuzilganligini tekshiradi 
print(password.isalpha())

# isdigit() - matn toliq raqamlardan tuzilganligini tekshiradi 
print(password.isdigit())

# islanum() - matn toliq raqam yoki toliq harf yoki aralash tuzilgan bolsa ham true qiymat chiqadi 
pass1 = "sdn "

print(pass1.isalnum())

# isspace()  matn toliq bosh joy ekanligni tekshiradi 
a = ""
b = " "
c = ' '

print(a==b)

matn = '   salom    '
# print(len(matn))
# strip() - matn ikki yonidan bosh joylarni olib tshlaydi 
print(matn.strip() + "salom")

# ends va start with - bilan boshlansa yoki bilan tugasa
famil = "Ayubov"
print(famil.endswith("a"))
print(famil.startswith("a"))

matn = "salom python python python"
# replace() - orin almashtirish uchun
print(matn.replace("python","hayr"))

ism = "ali"
famil = 'kamolov'
print(ism+" " +famil)
# f" " - f string bu matnlar ichida qiymatlarni chaqirishga yordam beradi 
print(f"salom {ism} wefwef  {famil}")

# input() - vazifasi uning ichiga yozilgan matn bu uning sharti yani unga kiritlishi kerak bolgan qiymatni tushuntirish uchun yoziladi va sizga teminalda qiymat kiirtish uchun joy ochib beradi 
ism = input("ismigizni kiriting: ")
famil = input("familiyangizni  kiriting: ")
print(f"salom {ism.upper()} {famil}")

# input orqali  7 narsa ism hamma katta harfda, familiya kichik harf ,yosh , yashash manzil , oqish joyi , qiziqish , boy , vazn 

# "" '' """ """

"o'rik "
""" "  weion1903rut3408yr(^*)^(Q_@$(@&%)_#*(@#%&))"""


# input() - malumot kiritish uchun oyna ochadi
soz = input("nimadur kiting: ")
print(type(soz))
a = "34" 
b = "543"
# print(a+b)
print(int(a) + int(b))


a = int(input("a sonini kiriting: "))
b = int(input("b sonini kiriting: "))
print(a+b)
# int() - str float yoki boshqa turdagi ozgaruvchini butun son holatiga olib keladi


# foydalanuvchidan qoylar sonini sorang  va har bir qoy narhini sorang  , soliq ham sorang umumiy nardan soliqni olib tashlab uning qolda qoladigan summani hisoblang 

matn = input("matn kiriting: ")
# index() - buni vazifasi berilgan elementni indexinin topib beradi 
print(matn.index("a"))


# max min - min eng kichigi mx eng kattasi 
soz = "ishla1ringyaxsAhiZmialize>bo"
print(max(soz))

matn= "salom qalesan       ishlaring yaxhsimi"
# split() - ajratmoq 
print(matn.split())

ism = "tursunxon"
print(ism[ : : -1])

