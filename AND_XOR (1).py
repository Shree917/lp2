# s1 = input("Enter a string")
s = "Hello World"

print("Original String: ",s)

and_result = ""
xor_result = ""

for c in s:
    ascii_value = ord(c)

    and_chr = chr(ascii_value & 127)
    and_result+= and_chr

    xor_chr = chr(ascii_value ^ 127)
    xor_result += xor_chr


print("after AND with 127, And Result: \n", and_result)
print("after XOR with 127, XOR Result: \n", xor_result)
print()
