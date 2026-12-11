s="DonGa mahesh"
#Case Conversions
print(s.upper())
print(s.lower())
print(s.capitalize())
print(s.title())
print(s.swapcase())

#String Searching
print(s.find('a')) #First occurance
print(s.rfind('a')) #Last occurance
print(s.index('o'))#First occurance
print(s.rindex('h')) #last Occurance
print(s.count('a'))

#String VAlidation methods
print("Python123".isalnum())
print("Hello world".isalpha())
print("".isalpha())
print("".isalnum())
print("233".isnumeric())
print("Donga".isalpha())
print("Donga_Mahesh".isalpha())
print("Donga_Mahesh".isalnum())
print("python".isalnum())
print("1234".isalnum())
print("125".isdigit())
print("1.25".isdigit())
print("-123".isdigit())

print("\t".isspace())
print("\n".isspace())
print("".isspace())
print(" ".isspace())
print("A ".isspace())

print("1234".isupper())
print("Donga".isupper())
print("DONGA".isupper())

print("Hello".istitle())
print("HELLO".istitle())

print("abc".isidentifier())
print("su@ja__n".isidentifier())

s="       python          "     #STRIPING
print(s.strip())
print(s.lstrip())
print(s.rstrip())

s="ORD12345"
print(s.removeprefix("ORD"))
s="resume.pdf"
print(s.removesuffix(".pdf"))

s="I Love English"
print(s.replace("English","MATHS"))
print(s.replace(" ",""))

s="     this     is A String"
s=s.strip()
s=s.split()
s.reverse()
print(" ".join(s))

s="string is"
# print(s[::-1]) # Reverse
s=s.strip()
s=s.split()
print( s[-1])






