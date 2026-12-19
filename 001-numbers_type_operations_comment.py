
#! Python'da üç temel sayısal tür vardır: int, float ve complex.
#? 1- Integer (int) = Tam sayıları ifade eder.
#  2- Float (float) = Ondalıklı sayıları ifade eder.

#! Python has three basic numeric types: int, float and complex.
#? 1- Integer (int) = Expresses integers.
#  2- Float (float) = Expresses decimal numbers.

#! Tip Kontrolü:
# type() işlevini kullanarak herhangi bir nesnenin veri türünü alabilirsiniz 

#! Type Check:
# You can get the data type of any object using the type() function

type(3)  # <class 'int'>
type(3.0)  # <class 'float'>


#! Temel İşlemler:
#? + : Toplama İşlemi
# - : Çıkarma İşlemi
#? / : Bölme İşlemi
# * : Çaprma İşlemi
#? ** : Üssü İşlemi
# % : Mod İşlemi
#? // : Tam Bölme İşlemi

#! Basic Operations:
#? + : Addition Operation
# - : Subtraction
#? / : Division
# * : Multiplication
#? ** : Base Operation
# % : Mod Operation
#? // : Complete Division

#! Not: Bölme işleminin sonucu her zaman float.
#! Not: İşlem önceliği: parantez, üs, çarpma/bölme/mod/tam bölme, toplama/çıkarma.
#! Note: The result of division is always float.
#! Note: Precedence: parentheses, exponentiation, multiplication/division/modulo/floor division, addition/subtraction.

3 + 3  # 6 type(3 + 3) <class 'int'> 
3.0 + 3  # 6.0 type(3.0 + 3) <class 'float'>
4 - 1  # 3 type(4 - 1) <class 'int'>
4 - 1.0  # 3.0 type(4 - 1.0) <class 'float'>
10 / 3  # 3.3333333333333335 type(10 / 3) <class 'float'>
10 / 5  # 2.0 type(10 / 5) <class 'float'>
2 ** 3  # 8 type(2 ** 3) <class 'int'>
2 ** 3.0  # 8.0 type(2 ** 3.0) <class 'float'>
10.0 % 2  # 0.0 tpye(10.0 % 2) <class 'float'>
10 % 2  # 0 type(10 % 2) <class 'int'>
10 // 3 # 3 type(10 // 3) <class 'int'>
10.0 // 3  # 3.0 type(10.0 // 3) <class 'float'>

#! Not: int ve float arasındaki temel aritmetik işlemler genellikle float sonuç verir.
#! Note: Basic arithmetic between int and float generally returns float.


#! Yorum Satırı:
"""
- Yorum satırı eklemek için '#' satır bu işaret ile başlamalıdır. 
- Satır sonu yorumlarında # işaretinden önce 2 boşlup # işaretinden sonra 1 boşluk bırakılmalıdır.
- Çok uzun bir yazıyı yoruma almak isetsek başına ve sonun 3 adet " işareti eklemeliyiz.
"""

print("Hello World!!!")  # print bir fonksiyondur. Eğer ekrana bir değer bastırmak istersek print fonksiyonunu kullanırız.

#! Comment Line:
"""
- To add a comment line, the '#' line must start with this sign. 
- End-of-line comments must have 2 spaces before the # sign and 1 space after the # sign.
- If we want to comment a very long article, we should add 3 "" signs at the beginning and at the end.
"""

# Triple-quoted strings are string literals, not comments.
# Üç tırnaklı ifadeler yorum değil, string literalidir.
print(type(2 + 3j))
print(10 // 3, 10 % 3, 2 ** 3)
