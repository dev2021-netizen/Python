# Taking total amont as input from user
amount = int(input("Please enter amount for withdraw :"))

#Calculating the number of nores of different denominations
note_1 = amount//100
note_2 = (amount%100)//50
note_3 = ((amount%100)%50)//10


#Printing notes
print("notes of 100 THB" , note_1)
print("notes of 50 THB" , note_2)
print("coins of 10 THB" , note_3)