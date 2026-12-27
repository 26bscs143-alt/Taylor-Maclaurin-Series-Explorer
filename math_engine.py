import sympy as sp
import streamlit as st

# Mathematical variable
x = sp.symbols('x')

# Supported mathematical functions
FUNCTIONS = {
    "sin(x)": sp.sin(x),
    "cos(x)": sp.cos(x),
    "exp(x)": sp.exp(x),
    "log(1+x)": sp.log(1 + x),
    "sqrt(1+x)": sp.sqrt(1 + x),
    "1/(1-x)": 1 / (1 - x)
}
@st.cache_data
# Taylor and Maclaurin Series Calculation
def calculate_series(function_name, center, degree, series_type):

    if function_name not in FUNCTIONS:
        raise ValueError("Unsupported function")

    if not isinstance(degree, int) or degree < 1 or degree > 20:
        raise ValueError("Degree must be between 1 and 20")

    if series_type == "Maclaurin":
        center = 0

    elif series_type != "Taylor":
        raise ValueError("Invalid series type")

    if not isinstance(center, (int, float)):
        raise ValueError("Expansion center must be a number")

    if series_type == "Taylor":

        if function_name == "log(1+x)" and center <= -1:
            raise ValueError(
                "For log(1+x), expansion center must be greater than -1"
            )

        if function_name == "sqrt(1+x)" and center < -1:
            raise ValueError(
                "For sqrt(1+x), expansion center must be at least -1"
            )

    function = FUNCTIONS[function_name]

    polynomial = sp.series(
        function,
        x,
        center,
        degree + 1
    ).removeO()

    return {
        "function": function,
        "polynomial": sp.expand(polynomial),
        "center": center,
        "degree": degree,
        "type": series_type
    }




# Step-by-Step Series Expansion
def get_expansion_steps(polynomial, center=0):

    shifted_x = sp.symbols('shifted_x')

    # Express polynomial in powers of (x - center)
    shifted_polynomial = sp.expand(
        polynomial.subs(x, shifted_x + center)
    )

    polynomial_terms = sp.Poly(
        shifted_polynomial, shifted_x
    ).terms()

    steps = []
    current_polynomial = 0

    # Arrange terms from lowest power to highest power
    for index, (powers, coefficient) in enumerate(
        sorted(polynomial_terms, key=lambda item: item[0][0]),
        start=1
    ):

        power = powers[0]

        term = coefficient * (x - center) ** power
        current_polynomial += term

        steps.append({
            "Step": index,
            "Term": sp.latex(term),
            "Polynomial": current_polynomial
        })

    return steps




# Taylor Remainder and Error Bound Analysis
def calculate_remainder_analysis(
    function,
    polynomial,
    center,
    degree,
    x_value
):

    # Validate test value for logarithmic and square root functions
    if function == sp.log(1 + x) and x_value <= -1:
        raise ValueError(
            "For log(1+x), test value must be greater than -1"
        )

    if function == sp.sqrt(1 + x) and x_value < -1:
        raise ValueError(
            "For sqrt(1+x), test value must be at least -1"
        )

    actual_value = float(function.subs(x, x_value))
    approximate_value = float(polynomial.subs(x, x_value))

    actual_error = abs(actual_value - approximate_value)

    remainder = sp.simplify(function - polynomial)

    next_derivative = sp.diff(function, x, degree + 1)

    lower = min(center, x_value)
    upper = max(center, x_value)

    error_bound = None
    maximum_derivative = None

    try:

        if lower == upper:
            maximum_derivative = 0.0
            error_bound = 0.0

        elif function == sp.sin(x) or function == sp.cos(x):
            maximum_derivative = 1.0

        elif function == sp.exp(x):
            maximum_derivative = float(sp.exp(upper))

        elif function == sp.log(1 + x):
            maximum_derivative = abs(
                float(next_derivative.subs(x, lower))
            )

        elif function == sp.sqrt(1 + x):

            if lower <= -1:
                raise ValueError(
                    "A finite error bound is unavailable "
                    "when the interval reaches x = -1"
                )

            maximum_derivative = abs(
                float(next_derivative.subs(x, lower))
            )
            
        elif function == 1 / (1 - x):

            if lower <= 1 <= upper:
                raise ValueError(
                    "A finite error bound is unavailable "
                    "when the interval crosses x = 1"
                )

            nearest_point = lower if lower > 1 else upper

            maximum_derivative = (
                float(sp.factorial(degree + 1))
                / abs(1 - nearest_point) ** (degree + 2)
            )

        if maximum_derivative is not None:
            error_bound = (
                maximum_derivative
                * abs(x_value - center) ** (degree + 1)
                / float(sp.factorial(degree + 1))
            )

    except Exception:
        maximum_derivative = None
        error_bound = None

    return {
        "actual_value": actual_value,
        "approximate_value": approximate_value,
        "actual_error": actual_error,
        "remainder": remainder,
        "maximum_derivative": maximum_derivative,
        "error_bound": error_bound
    }


# Convergence Interval Calculation
def calculate_convergence_interval(function_name, center, series_type):

    if series_type == "Maclaurin":
        center = 0

    if function_name == "log(1+x)":

        if center <= -1:
            raise ValueError(
                "For log(1+x), center must be greater than -1"
            )

        return {
            "left": -1,
            "right": 2 * center + 1,
            "left_inclusive": False,
            "right_inclusive": True
        }

    elif function_name == "1/(1-x)":

        if center == 1:
            raise ValueError(
                "1/(1-x) is undefined at expansion center x = 1"
            )

        radius = abs(1 - center)

        return {
            "left": center - radius,
            "right": center + radius,
            "left_inclusive": False,
            "right_inclusive": False
        }

    return None

# Testing the Mathematical Engine
if __name__ == "__main__":

    result = calculate_series(
        function_name="sin(x)",
        center=0,
        degree=5,
        series_type="Maclaurin"
    )


# Convergence Interval Calculation
def calculate_convergence_interval(function_name, center, series_type):

    if series_type == "Maclaurin":
        center = 0

    if function_name == "log(1+x)":

        if center <= -1:
            raise ValueError(
                "For log(1+x), center must be greater than -1"
            )

        return {
            "left": -1,
            "right": 2 * center + 1,
            "left_inclusive": False,
            "right_inclusive": True
        }

    elif function_name == "1/(1-x)":

        if center == 1:
            raise ValueError(
                "1/(1-x) is undefined at expansion center x = 1"
            )

        radius = abs(1 - center)

        return {
            "left": center - radius,
            "right": center + radius,
            "left_inclusive": False,
            "right_inclusive": False
        }

    return None
    

    print("Original Function:", result["function"])
    print("Series Type:", result["type"])
    print("Polynomial:", result["polynomial"])
    print("Degree:", result["degree"])
