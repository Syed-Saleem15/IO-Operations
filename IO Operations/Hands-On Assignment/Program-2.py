n=int(input("Enter the number of lines you want to read:"))
f1 = open(r"C:\Users\PC\Desktop\1CRR2CS199_Syed Saleem\IO Operations\Hands-On Assignment\sample.txt", "r+")
for i in range(n):
    line = f1.readline()
    if not line:
        break
    print(line) 
    
f1.close()

