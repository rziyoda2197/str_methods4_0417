#1-misol
matn = "hello"

if matn.isalpha():
    print(matn.upper())          # Natija: HELLO
else:
    print(matn)

#2-misol
matn = "1234"

if matn.isdigit():
    print(matn.zfill(8))         # Natija: 00001234
else:
    print(matn)

#3-misol
matn = "python string metodlari"
print(matn.title())              # Natija: Python String Metodlari

#4-misol
matn = "PyThOn"
print(matn.lower())              # Natija: python

#5-misol
matn = "PyThOn"
print(matn.upper())              # Natija: PYTHON
