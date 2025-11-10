word = input("Enter a word to find its frequency: ")
f1 = open(r"C:\Users\PC\Desktop\1CRR2CS199_Syed Saleem\IO Operations\Hands-On Assignment\sample.txt", "r")
content = f1.read()
f1.close()

freq= content.split()
count = freq.count(word)
print(f"The word {word} occurs {count} time in the file")
