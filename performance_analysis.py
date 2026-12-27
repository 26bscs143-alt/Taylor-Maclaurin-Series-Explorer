
import time
import sympy as sp

from math_engine import x


def measure_execution_time(function, center, degrees):

    results = []

    for degree in degrees:

        start_time = time.perf_counter()

        polynomial = sp.series(
            function,
            x,
            center,
            degree + 1
        ).removeO()

        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000

        results.append({
            "Degree": degree,
            "Execution Time (ms)": round(execution_time, 6),
            "Polynomial Terms": len(sp.Add.make_args(
                sp.expand(polynomial)
            ))
        })

    return results


def get_complexity_description():

    return {
        "Analysis": "Taylor/Maclaurin polynomial generation",
        "Input Size": "Polynomial degree (n)",
        "Theoretical Note": (
            "The computation cost depends on the function, "
            "symbolic differentiation and expression simplification. "
            "There is no single universal Big-O bound for all "
            "SymPy symbolic expressions."
        )
    }
