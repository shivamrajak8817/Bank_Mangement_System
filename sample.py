data=[ {"name": "shivam Rajak", "age": 20, "email": "shivamrajak8817@gmail.com", "pin": 2222, "Account": "H x 0 T 0 9 2 D", "balance": 0, "mobile_no": 8817991042}]


account= input('Enter Acc')
pin= int(input('Enter pin'))
user_data=[i for i in data if i['Account']==account and i ['pin']==pin]
print(user_data)

if user_data== False:
    print('no such user')

else:
    balance = int(input('Amount:  '))
    user_data[0]['balance'] +=balance
    print(user_data)    

    