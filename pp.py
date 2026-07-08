bill_total = 1500.00  
friends_list = ["Abebe", "Aster", "Chala", "Marta"]
number_of_people = len(friends_list)
def split_bill(total, people, tip_rate=0.10):
    # Step 3: Compute total with tip and divide
    total_with_tip = total * (1 + tip_rate)
    amount_per_person = total_with_tip / people
    return amount_per_person
individual_share = split_bill(bill_total, number_of_people)
for name in friends_list:
    print(f"{name}'s share: {individual_share:.2f} ETB")