#task1
tax_rate = 0.13

def calculate_tax(income: float) -> tuple[float, float]: #-> return values will be in format after ->
    """Calculates income tax and net income.

    Args:
        income (float): Annual gross income.

    Returns:
        tuple[float, float]: Calculated tax amount and net income.
    """
    tax = income * tax_rate
    net_income = income - tax
    return tax, net_income

income = float(input("Enter annual income: "))
tax, net_income = calculate_tax(income)

print(f"Total income: {income:,.2f} RUB".replace(",", " "))
print(f"Calculated tax amount: {tax:,.2f} RUB".replace(",", " "))
print(f"Net income after tax: {net_income:,.2f} RUB".replace(",", " "))

#task2
def calculate_bmi(weight: float, height: float) -> float:
    """Calculates Body Mass Index (BMI).

    Args:
        weight (float): Body weight in kilograms.
        height (float): Body height in meters.

    Returns:
        float: Calculated BMI value.
    """
    bmi = weight / (height ** 2)
    return bmi

weight, height = map(float, input("Enter weight (kg) and height (m) separated by space: ").split())
bmi = calculate_bmi(weight, height)
print(f"Your Body Mass Index (BMI): {bmi:.1f}")

#task3
usd_to_rub = 95.50

def convert_usd_to_rub(amount_usd: float) -> float:
    """Converts amount from US dollars to Russian rubles.

    Args:
        amount_usd (float): Amount in USD.

    Returns:
        float: Equivalent amount in RUB.
    """
    amount_rub = amount_usd * usd_to_rub
    return amount_rub

usd = float(input("Enter amount in dollars: "))
rub = convert_usd_to_rub(usd)
print(f"{usd:.2f} USD = {rub:.2f} RUB")

#task4
import math as m

def calculate_rectangle_area(width: float, height: float) -> float: 
    """Calculates area of rectangle.

    Args:
        width (float): Width of rectangle.
        height (float): Height of rectangle.

    Returns:
        float: Area of rectangle.
    """
    area = width * height
    return area

def calculate_circle_area(radius: float) -> float:
    """Calculates area of circle.

    Args:
        radius (float): Radius of circle.

    Returns:
        float: Area of circle.
    """
    area = m.pi * (radius ** 2)
    return area

w = float(input("Enter width of rectangle: "))
h = float(input("Enter height of rectangle: "))
print(f"Rectangle area: {calculate_rectangle_area(w, h):.2f}")

r = float(input("Enter radius of circle: "))
print(f"Circle area: {calculate_circle_area(r):.2f}")

#task5
def dispense_cash(amount: int) -> None:
    """Calculates and prints number of bills for cash withdrawal.

    Args:
        amount (int): Withdrawal amount (multiple of 100).

    Returns:
        None: Prints bill breakdown to console.
    """
    denominations = (5000, 2000, 1000, 500, 200, 100)
    print("Cash dispensing:")
    for bill in denominations:
        count = amount // bill
        amount %= bill
        print(f"{bill} RUB bills: {count} pcs.")

withdrawal_amount = int(input("Enter withdrawal amount (multiple of 100): "))
dispense_cash(withdrawal_amount)

#task6
import math as m

def calculate_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculates Euclidean distance between two points.

    Args:
        x1, y1 (float): Coordinates of first point.
        x2, y2 (float): Coordinates of second point.

    Returns:
        float: Distance between points.
    """
    distance = m.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return distance

def calculate_triangle_area(a: float, b: float, c: float) -> float:
    """Calculates area of triangle using Heron's formula.

    Args:
        a, b, c (float): Lengths of triangle sides.

    Returns:
        float: Area of triangle.
    """
    p = (a + b + c) / 2
    area = m.sqrt(p * (p - a) * (p - b) * (p - c))
    return area

x1, y1 = map(float, input("Enter coordinates of point A (x1 y1): ").split())
x2, y2 = map(float, input("Enter coordinates of point B (x2 y2): ").split())
x3, y3 = map(float, input("Enter coordinates of point C (x3 y3): ").split())

side_a = calculate_distance(x1, y1, x2, y2)
side_b = calculate_distance(x2, y2, x3, y3)
side_c = calculate_distance(x1, y1, x3, y3)

area = calculate_triangle_area(side_a, side_b, side_c)
print(f"Triangle area: {area:.2f}")

#task7
fuel_price_rub = 49.5
distance_unit_km = 100

def calculate_trip_cost(
    distance_km: float,
    consumption_per_100km: float,
    fuel_price: float = fuel_price_rub,
) -> tuple[float, float]:
    """Calculates required fuel volume and total trip cost.

    Args:
        distance_km (float): Trip distance in kilometers.
        consumption_per_100km (float): Fuel consumption in liters per 100 km.
        fuel_price (float): Price per liter of fuel in RUB.

    Returns:
        tuple[float, float]: Required fuel in liters and total cost in RUB.
    """
    fuel_needed = distance_km * (consumption_per_100km / distance_unit_km)
    total_cost = fuel_needed * fuel_price
    return fuel_needed, total_cost

distance = float(input("Enter trip distance (km): "))
consumption = float(input("Enter fuel consumption (liters per 100 km): "))

liters, cost = calculate_trip_cost(distance, consumption)
print(f"Fuel needed: {liters:.2f} L")
print(f"Trip cost: {cost:.2f} RUB")