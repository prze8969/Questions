def compute_electricity_bill(units: int) -> float:
    """
    Calculate the electricity bill.

    - <=200 units : 0.5 per unit
    - <= 400 units : 0.75 per unit + 150 extra
    - > 400 units : 0.90 per unit + 300 extra

    Args:
        units (int): Number of units consumed.

    Returns:
        float: Total amount to be paid.
    """
    cost=0
    if units<=200:
        cost=units*0.5
    elif units<=400:
        cost = units*0.75 + 150
    else :
        cost = 0.90*units + 300
    
    return cost

print(compute_electricity_bill(200))
print(compute_electricity_bill(210))
print(compute_electricity_bill(412))