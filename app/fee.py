def calculate_fee(amount: float) -> float:
    """
    Calculates the Wiremit transfer fee.
    Rules: 3% of the amount, with a minimum fee of $2.00.
    Amounts must be strictly between $10.00 and $1000.00.
    """
    # I check the allowed amount range before calculating the fee.
    if amount < 10.00 or amount > 1000.00:
        raise ValueError("Amount must be between 10.00 and 1000.00")
    
    # I calculate the fee at 3%.
    fee = amount * 0.03
    
    # I apply the $2 minimum fee.
    if fee < 2.00:
        fee = 2.00
        
    # I keep the result to two decimal places for currency.
    return round(fee, 2)