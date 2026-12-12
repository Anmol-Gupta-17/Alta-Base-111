# Write a program that takes the original price of an item, a discount percentage, and a sales tax percentage. Calculate the final payable price. Note: Discount is applied first to the original price, and tax is applied on the discounted price.
og_price = float(input("Enter Original Price : "))
dp = float(input("Enter Discount Percentage : "))
stp = float(input("Enter Sales Tax Percentage : "))

discount_amount = og_price * dp / 100
discounted_price = og_price - discount_amount
sales_tax = discounted_price * stp / 100
final_price = discounted_price + sales_tax

print(f"Discounted Price : {discounted_price:.2f}")
print(f"Final Price : {final_price:.2f}")
