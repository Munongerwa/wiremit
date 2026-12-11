import pytest
from app.fee import calculate_fee

# I use pytest.mark.parametrize to check several amounts and expected fees.
@pytest.mark.parametrize("amount, expected_fee", [
    (10.00, 2.00),    # The 3% fee is below the $2 minimum.
    (50.00, 2.00),    # The 3% fee is still below the minimum.
    (66.67, 2.00),    # The fee rounds to $2.00.
    (100.00, 3.00),   # The 3% fee is $3.00.
    (1000.00, 30.00), # The 3% fee is $30.00.
])
def test_calculate_fee(amount, expected_fee):
    assert calculate_fee(amount) == expected_fee

def test_calculate_fee_below_minimum():
    # I check that an amount below the minimum is rejected.
    with pytest.raises(ValueError, match="Amount must be between 10.00 and 1000.00"):
        calculate_fee(9.99)

def test_calculate_fee_above_maximum():
    with pytest.raises(ValueError, match="Amount must be between 10.00 and 1000.00"):
        calculate_fee(1000.01)