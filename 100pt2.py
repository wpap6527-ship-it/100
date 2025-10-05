amount=int(input("please enter the amount"))
note_1=amount//100
note_2=(amount%100)//50
note_3=((amount%100)%50)//10
note_4=(((amount%100)%50)%10)//5
print("notes of 100 dhiram",note_1)
print("notes 0f 50 dhiram",note_2)
print("notes of 10 dhiram",note_3)
print("note of 5 dhiram", note_4)