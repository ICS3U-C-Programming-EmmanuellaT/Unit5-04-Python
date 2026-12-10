#!/usr/bin/env python3
# Created By: Emmanuella Taiwo
# created on 12th december, 2026
# This program get a calculating operator form the user and
#  two numbers and prints out the result of the operation

from unittest import result


def calculate(sign_char, first_number, second_number):
    if sign_char == "+":
        return first_number + second_number
    elif sign_char == "-":
        return first_number - second_number
    elif sign_char == "*":
        return first_number * second_number
    elif sign_char == "/":
        return first_number / second_number
    elif sign_char == "**":
        return first_number ** second_number
    elif sign_char == "%":
        return first_number % second_number
    else:
        return "Invalid operator"


def main():
    try:
        sign_char = input("Enter the operator (+, -, *, /, **, %): ")
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
        operation = calculate(sign_char, first_number, second_number)
        print("The result is: {0}".format(operation))
    except ValueError:
        print("One or more of the values entered is not a valid number.")


if __name__ == "__main__":
    main()
