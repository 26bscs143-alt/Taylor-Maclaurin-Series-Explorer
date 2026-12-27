import sympy as sp
from math_engine import x


def validate_test_value(function, x_value):

    if function.has(sp.log) and x_value <= -1:
        raise ValueError(
            "For log(1+x), test value must be greater than -1"
        )

    if function.has(sp.sqrt) and x_value < -1:
        raise ValueError(
            "For sqrt(1+x), test value must be at least -1"
        )


def calculate_error(actual_value, approximate_value):

    absolute_error = abs(actual_value - approximate_value)

    if actual_value != 0:
        percentage_error = (
            absolute_error / abs(actual_value)
        ) * 100
    else:
        percentage_error = None

    return {
        "absolute_error": absolute_error,
        "percentage_error": percentage_error
    }


def compare_values(function, polynomial, x_value):

    validate_test_value(function, x_value)

    actual_value = float(function.subs(x, x_value))
    approximate_value = float(polynomial.subs(x, x_value))

    return calculate_error(
        actual_value,
        approximate_value
    )


def compare_degrees(function, center, x_value):

    validate_test_value(function, x_value)

    degrees = [1, 3, 5, 7, 10]
    results = []

    actual_value = float(function.subs(x, x_value))

    for degree in degrees:

        polynomial = sp.series(
            function,
            x,
            center,
            degree + 1
        ).removeO()

        approximate_value = float(
            polynomial.subs(x, x_value)
        )

        errors = calculate_error(
            actual_value,
            approximate_value
        )

        results.append({
            "Degree": degree,
            "Approximation": approximate_value,
            "Absolute Error": errors["absolute_error"],
            "Percentage Error": errors["percentage_error"]
        })

    return results
