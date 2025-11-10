f1 = open(r"C:\Users\PC\Desktop\1CRR2CS199_Syed Saleem\IO Operations\Mini-Projects\sample1.txt", "r")
content = f1.read()
f1.close()

total_lines = content.count("\n") + 1
if total_lines <= 12:
    time_str = f"{total_lines} AM"
else:
    time_str = f"{total_lines - 12} PM"
    
words = content.lower().split()

freq = {}
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

ans = max(freq, key=freq.get)

print(f"Meeting time: {time_str}")
print(f"Meeting place: {ans.capitalize()} Street")
