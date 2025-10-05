print("enter marks obtained in 4 subjects")
math=int(input("enter your marks"))
english=int(input("enter your marks"))
hindi=int(input("enter your marks"))
science=int(input("enter your marks"))
sum=math+english+science+hindi
print("the sum of 4 subject marks is :",sum)
perc=(sum/400)*100
print(end="percentage mark = ")
print(perc)
