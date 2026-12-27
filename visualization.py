import numpy as np
import sympy as sp
import plotly.graph_objects as go

from math_engine import x


def create_comparison_plot(function, polynomial, center):

    x_values = np.linspace(center - 5, center + 5, 400)

    actual_func = sp.lambdify(x, function, modules="numpy")
    approx_func = sp.lambdify(x, polynomial, modules="numpy")

    with np.errstate(all="ignore"):
        actual_values = np.asarray(actual_func(x_values))
        approximate_values = np.asarray(approx_func(x_values))

    actual_values = np.real_if_close(actual_values)
    approximate_values = np.real_if_close(approximate_values)

    if np.iscomplexobj(actual_values):
        actual_values = np.where(
            np.abs(np.imag(actual_values)) < 1e-10,
            np.real(actual_values),
            np.nan
        )

    if np.iscomplexobj(approximate_values):
        approximate_values = np.where(
            np.abs(np.imag(approximate_values)) < 1e-10,
            np.real(approximate_values),
            np.nan
        )

    actual_values = np.asarray(actual_values, dtype=float)
    approximate_values = np.asarray(approximate_values, dtype=float)

    actual_values[~np.isfinite(actual_values)] = np.nan
    approximate_values[~np.isfinite(approximate_values)] = np.nan

    figure = go.Figure()

    figure.add_trace(go.Scatter(
        x=x_values,
        y=actual_values,
        mode="lines",
        name="Original Function"
    ))

    figure.add_trace(go.Scatter(
        x=x_values,
        y=approximate_values,
        mode="lines",
        name="Taylor Polynomial",
        line=dict(dash="dash")
    ))

    figure.update_layout(
        title="Original Function vs Taylor Approximation",
        xaxis_title="x",
        yaxis_title="f(x)",
        template="plotly_dark",
        hovermode="x unified"
    )

    return figure


def create_error_plot(function, polynomial, center):

    x_values = np.linspace(center - 5, center + 5, 400)

    # Convert SymPy expressions into fast NumPy functions
    actual_function = sp.lambdify(x, function, modules="numpy")
    approximate_function = sp.lambdify(x, polynomial, modules="numpy")

    try:
        with np.errstate(all="ignore"):

            actual_values = np.asarray(
                actual_function(x_values)
            )

            approximate_values = np.asarray(
                approximate_function(x_values)
            )

            error_values = np.abs(
                actual_values - approximate_values
            )

            # Remove invalid and complex values
            error_values = np.where(
                np.isfinite(error_values)
                & (np.abs(np.imag(error_values)) < 1e-10),
                np.real(error_values),
                np.nan
            )

    except (ValueError, TypeError, OverflowError):
        error_values = np.full(len(x_values), np.nan)

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=x_values,
            y=error_values,
            mode="lines",
            name="Absolute Error",
            fill="tozeroy"
        )
    )

    figure.update_layout(
        title="Taylor Approximation Error",
        xaxis_title="x",
        yaxis_title="Absolute Error",
        template="plotly_dark",
        hovermode="x unified"
    )

    return figure




def create_degree_comparison_plot(function, center):

    degrees = [1, 3, 5, 7, 10]
    x_values = np.linspace(center - 5, center + 5, 400)

    figure = go.Figure()

    # Calculate original function using NumPy
    actual_function = sp.lambdify(x, function, modules="numpy")

    try:
        with np.errstate(all="ignore"):
            actual_values = np.asarray(actual_function(x_values))

            actual_values = np.where(
                np.isfinite(actual_values)
                & (np.abs(np.imag(actual_values)) < 1e-10),
                np.real(actual_values),
                np.nan
            )

    except (ValueError, TypeError, OverflowError):
        actual_values = np.full(len(x_values), np.nan)

    figure.add_trace(
        go.Scatter(
            x=x_values,
            y=actual_values,
            mode="lines",
            name="Original Function",
            line=dict(width=4)
        )
    )

    # Generate and evaluate each polynomial
    for degree in degrees:

        polynomial = sp.series(
            function,
            x,
            center,
            degree + 1
        ).removeO()

        polynomial_function = sp.lambdify(
            x,
            polynomial,
            modules="numpy"
        )

        try:
            with np.errstate(all="ignore"):
                approximate_values = np.asarray(
                    polynomial_function(x_values)
                )

                approximate_values = np.where(
                    np.isfinite(approximate_values)
                    & (np.abs(np.imag(approximate_values)) < 1e-10),
                    np.real(approximate_values),
                    np.nan
                )

        except (ValueError, TypeError, OverflowError):
            approximate_values = np.full(len(x_values), np.nan)

        figure.add_trace(
            go.Scatter(
                x=x_values,
                y=approximate_values,
                mode="lines",
                name=f"Degree {degree}",
                line=dict(dash="dash")
            )
        )

    figure.update_layout(
        title="Taylor Polynomial Degree Comparison",
        xaxis_title="x",
        yaxis_title="f(x)",
        template="plotly_dark",
        hovermode="x unified"
    )

    return figure


def create_performance_plot(performance_results):

    degrees = [
        item["Degree"] for item in performance_results
    ]

    execution_times = [
        item["Execution Time (ms)"] for item in performance_results
    ]

    figure = go.Figure()

    figure.add_trace(go.Bar(
        x=degrees,
        y=execution_times,
        name="Execution Time",
        text=execution_times,
        textposition="outside"
    ))

    figure.update_layout(
        title="Polynomial Degree vs Execution Time",
        xaxis_title="Polynomial Degree",
        yaxis_title="Execution Time (milliseconds)",
        template="plotly_dark"
    )

    return figure