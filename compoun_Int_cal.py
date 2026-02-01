# Accept the principal amount(P), annual interest rate(r), the number of years(t), and number of times interest is compounded per year(n) write a program to calculate the compound interest. The formula to calculate compound interest is: 𝐴 = 𝑃×(1+𝑟/𝑛)^(n*𝑡) Where: A is the amount of money accumulated after n years, including interest. P is the principal amount (the initial sum of money). r is the annual interest rate (in decimal). t is the time the money is invested for in years. n is the number of times that interest is compounded per year. The compound interest is then calculated as CI=A−P.


P = float(input("Enter principal amount: "))
r = float(input("Enter annual interest rate: "))
t = float(input("Enter number of years: "))
n = int(input("Enter number of times interest is compounded per year: "))

A = P * (1 + r / n) ** (n * t)
CI = A - P

print("Total Amount:", round(A, 2))
print("Compound Interest:", round(CI, 2))
