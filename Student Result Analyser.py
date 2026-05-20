print("--------Student Result Analyser--------")
print("---10 std Marks---")
tamil=int(input("Enter Tamil mark: "))
english=int(input("Enter English mark: "))
maths=int(input("Enter Maths mark: "))
science=int(input("Enter Science mark: "))

lit_10=tamil+english
en_10=maths+science

print("---12 std Marks---")
tamil1=int(input("Enter Tamil mark: "))
english1=int(input("Enter English mark: "))
maths1=int(input("Enter Maths mark: "))
physics=int(input("Enter Physics mark: "))
chemistry=int(input("Enter chemistry marks: "))

lit_12=tamil1+english1
en_12=maths1+physics+chemistry

if(lit_10+lit_12>350 and en_10+en_12>450):
    print("You can try both Arts and Science or Engineering.Because You scored more in All Subjects")
elif (lit_10+lit_12>350 and en_10+en_12<460):
    print("You can try Arts and Science.Because You scored more in Languages.")
elif (lit_10+lit_12<360 and en_10+en_12>450):
    print("You can Engineering.Because You scored more in Core Subjects")
else:
    print("Your marks are low.So Try Arts and Science.Because of Fee Structue.")
