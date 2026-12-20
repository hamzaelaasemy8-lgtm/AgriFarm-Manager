"""AgriFarm Manager: standalone feed inventory calculator (Python 3)."""
import math


def number(prompt, minimum=0, strict=False):
    while True:
        try:
            value = float(input(prompt))
            if math.isfinite(value) and (value > minimum if strict else value >= minimum):
                return value
        except ValueError:
            pass
        print('Please enter a valid positive number.' if strict else 'Please enter a valid non-negative number.')


def main():
    print('AgriFarm Manager | Feed inventory')
    birds = number('Number of birds: ', strict=True)
    stock = number('Available feed (kg): ')
    intake = number('Daily intake per bird (g): ', strict=True)
    daily = birds * intake / 1000
    days = stock / daily
    print(f'Daily consumption: {daily:,.2f} kg')
    print(f'Estimated stock coverage: {days:.2f} days')
    print(f'Order in approximately {max(0, days - 2):.2f} days (48-hour buffer).')
    if days <= 2:
        print('ALERT: Order feed now.')
    print('Estimate assumes constant intake and flock size.')


if __name__ == '__main__':
    main()
