#generating an email using first and last name and 2 random numbers from your phone numbers
import random
first,last=input("What's your name? ").split()
phone=input("Enter phone number: ")

nom="".join(random.sample(phone,2))

mail=(first+last+nom+"@gmail.com").lower()

print(mail)
