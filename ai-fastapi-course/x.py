print(range(0, 12, 8))

for i in range(0, 12, 8):
    print(i)
    
print([0.0] * 128)

print(type(str(None)))
l = [1,2,3,4,5,6,7,8]
print(l[:-4])
print(bool("\n".join([])))
print("=====", l[:9])
l[0]=9
print(l)
print(l[:])
m = l * 5 
print(m) 
d = {"a":1, "b":2, "c":3}

t = {**d}
print(t, type(t))
