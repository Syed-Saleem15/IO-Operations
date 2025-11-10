inp=input("Enter a line to append to text file: ")
f1=open(r"C:\Users\PC\Desktop\1CRR2CS199_Syed Saleem\IO Operations\Hands-On Assignment\sample.txt", "a")
f1.write("\n"+inp)
f1.close()

print("Updated file after appending the content: ")
f1 = open(r"C:\Users\PC\Desktop\1CRR2CS199_Syed Saleem\IO Operations\Hands-On Assignment\sample.txt", "r")
print(f1.read())
f1.close()