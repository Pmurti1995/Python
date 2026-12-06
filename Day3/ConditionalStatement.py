#if

#Example 1 age>=18 eligible

# age = 15
# if age>=18:
#     print("Eligible to vote")


    #Example 2 check the amount after discount
    # amount = 500
    # discount = 0

    #Scenario1 will not print else
    # if amount >=800:
    #     discount = amount*10/100
    #     print("Actual amount after dicount:",amount-discount)

        # Scenario2 will also  print else statement
amount = 500
discount = 0
if amount > 800:
    discount = amount * 10 / 100

print("Actual amount after discount:",amount-discount)
