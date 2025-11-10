f1 = open(r"C:\Users\PC\Desktop\1CRR2CS199_Syed Saleem\IO Operations\Hands-On Assignment\sample.txt", "r")
content = f1.read()
f1.close()
words = content.split()
longest = max(words, key=len)
print("The longest word is:", longest)

