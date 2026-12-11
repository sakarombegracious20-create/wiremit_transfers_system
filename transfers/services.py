from decimal import Decimal, ROUND_HALF_UP

def calculate_fee(amount):
    """
    calculating a 3% transfer fee with a minimum amount of 2.00 on the least amount
    """
    amount = Decimal(str(amount))
    percentage_fee = amount * Decimal("0.03")
    percentage_fee= percentage_fee.quantize(Decimal("0.01"),
                                            rounding=ROUND_HALF_UP)
    minimum_fee = Decimal("2.00")
    
    return max(percentage_fee,minimum_fee)


# print(calculate_fee(10053536.567687878),'the fee')


# def fee_c(amount):
    
#     fee = amount * 0.03
#     if fee < 2:
#         fee = 2

#     return round(fee,3)


# print(fee_c(10053536.567687878),'second fee')