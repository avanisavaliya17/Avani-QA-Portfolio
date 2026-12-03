s="Tops Technologies"
  #01234567890123456 

#1. Case Conversion & Formatting

print(s) #Tops Technologies
print(s.capitalize()) #Tops technologies
print(s.casefold()) #tops technologies
print(s.lower()) #tops technologies
print(s.upper()) #TOPS TECHNOLOGIES
print(s.swapcase()) #tOPS tECHNOLOGIES
print("tops techologies".title()) #Tops Technologies
print(s.center(20, "*")) #*Tops Technologies**

#2. Counting, Searching & Replacing
print(s.count("o")) #3
print(s.endswith("es")) #True
print(s.find("log")) #11
print(s.index("T", 2)) #5
print(s.replace("o", "O")) #TOps TechnOlOgies

#3. Validation Methods (Return True or False)
print("tops123".isalnum()) #True
print("tops".isalnum()) #True
print("123".isalnum()) #True
print("tops 123".isalnum()) #False
print("tops".isalpha()) #True
print("123".isnumeric()) #True
print(s.istitle()) #True
print("tops".islower()) #True
print("TOPS".isupper()) #True
print(" ".isspace()) #True




