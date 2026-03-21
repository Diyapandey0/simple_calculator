"""This module contains the calculator functions for the formulas square, tri, lazy caterer, and magic squares"""
import math

def squareNums(n):
    """Calculates the square"""
    return n**2


def triNums(n):
    """Calculates the tri number"""
    return (n * (n + 1)) / 2


def lazyCaterer(n):
    """Calculates the lazy caterer number"""
    return (n**2 + n + 2) / 2


def magicSquares(n):
    """Calculates the magic squares number"""
    return (n * (n**2 + 1)) / 2


def run_calculator(input_formula, input_num):
    """Calls and returns results for the specified formulas"""
    calculator = [squareNums, triNums, lazyCaterer, magicSquares]
    formula = calculator[input_formula - 1]
    return_result = formula(input_num)
    return return_result


if __name__ == "__main__":
    print(
        "Choose which formula to use: 1 for square, 2 for tri, 3 for lazy caterer, 4 for magic squares"
    )
    input_formula = int(input())
    print(
        "Enter a number to calculate the square, tri, lazy caterer, and magic squares numbers"
    )
    input_num = int(input())

def hypotenuse(a, b):
    """Calculates the hypotenuse of a right triangle given two legs a and b"""
    return math.sqrt(a**2 + b**2)


def celsius_to_fahrenheit(celsius):
    """Converts a temperature in Celsius to Fahrenheit"""
    return (celsius * 9 / 5) + 32


def circle_area(radius):
    """Calculates the area of a circle given its radius"""
    return math.pi * radius**2

    result = run_calculator(input_formula, input_num)
    print(result)
