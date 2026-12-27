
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

    # Original function
    figure.add_trace(go.Scatter(
        x=x_values,
        y=actual_values,
        mode="lines",
        name="Original Function",
        line=dict(width=3)
    ))

    # Taylor polynomial with shaded error area
    figure.add_trace(go.Scatter(
        x=x_values,
        y=approximate_values,
        mode="lines",
        name="Taylor Polynomial",
        line=dict(dash="dash", width=2),
        fill="tonexty",
        fillcolor="rgba(255, 165, 0, 0.18)"
    ))

    # Fixed axis ranges
    valid_values = np.concatenate([
        actual_values[np.isfinite(actual_values)],
        approximate_values[np.isfinite(approximate_values)]
    ])

    if len(valid_values) > 0:
        y_min = np.min(valid_values)
        y_max = np.max(valid_values)

        padding = (y_max - y_min) * 0.08

        if padding == 0:
            padding = 1

        y_range = [
            y_min - padding,
            y_max + padding
        ]
    else:
        y_range = None

    figure.update_layout(
        title="Original Function vs Taylor Approximation",
        xaxis_title="x",
        yaxis_title="f(x)",
        template="plotly_dark",
        hovermode="x unified"
    )

    figure.update_xaxes(
        range=[center - 5, center + 5],
        autorange=False
    )

    if y_range is not None:
        figure.update_yaxes(
            range=y_range,
            autorange=False
        )

    return figure


def create_error_plot(function, polynomial, center):

    x_values = np.linspace(center - 5, center + 5, 400)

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

            error_values = np.where(
                np.isfinite(error_values)
                & (np.abs(np.imag(error_values)) < 1e-10),
                np.real(error_values),
                np.nan
            )

    except (ValueError, TypeError, OverflowError):
        error_values = np.full(len(x_values), np.nan)

    figure = go.Figure()
    
        # Convergence Interval Visualization
    convergence_interval = None

    if sp.simplify(function - sp.log(1 + x)) == 0:

        if center > -1:
            convergence_interval = (-1, 2 * center + 1)

    elif sp.simplify(function - (1 / (1 - x))) == 0:

        if center != 1:
            radius = abs(1 - center)

            convergence_interval = (
                center - radius,
                center + radius
            )

    if convergence_interval is not None:

        left, right = convergence_interval

        figure.add_vrect(
            x0=left,
            x1=right,
            fillcolor="rgba(0, 200, 120, 0.13)",
            line_width=0,
            layer="below",
            annotation_text="Convergence Interval",
            annotation_position="top left"
        )
        
                # Mark convergence interval endpoints
        figure.add_vline(
            x=left,
            line_dash="dash",
            line_width=2,
            line_color="red",
            annotation_text=f"Left: {left:.2f}",
            annotation_position="top"
        )

        figure.add_vline(
            x=right,
            line_dash="dash",
            line_width=2,
            line_color="green",
            annotation_text=f"Right: {right:.2f}",
            annotation_position="top"
        )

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


def create_term_animation_plot(function, expansion_steps, center):

    x_values = np.linspace(center - 5, center + 5, 400)

    actual_func = sp.lambdify(x, function, modules="numpy")

    with np.errstate(all="ignore"):
        actual_values = np.asarray(actual_func(x_values))

    actual_values = np.real_if_close(actual_values)

    if np.iscomplexobj(actual_values):
        actual_values = np.where(
            np.abs(np.imag(actual_values)) < 1e-10,
            np.real(actual_values),
            np.nan
        )

    actual_values = np.asarray(actual_values, dtype=float)
    actual_values[~np.isfinite(actual_values)] = np.nan

    polynomial_values = []
    term_values = []
    all_values = [actual_values]

    for index, step in enumerate(expansion_steps):

        polynomial = step["Polynomial"]

        approx_func = sp.lambdify(
            x, polynomial, modules="numpy"
        )

        term = polynomial if index == 0 else (
            polynomial - expansion_steps[index - 1]["Polynomial"]
        )

        term_func = sp.lambdify(x, term, modules="numpy")

        with np.errstate(all="ignore"):
            approx = np.asarray(approx_func(x_values))
            new_term = np.asarray(term_func(x_values))

        approx = np.real_if_close(approx)
        new_term = np.real_if_close(new_term)

        if np.iscomplexobj(approx):
            approx = np.where(
                np.abs(np.imag(approx)) < 1e-10,
                np.real(approx),
                np.nan
            )

        if np.iscomplexobj(new_term):
            new_term = np.where(
                np.abs(np.imag(new_term)) < 1e-10,
                np.real(new_term),
                np.nan
            )

        approx = np.asarray(approx, dtype=float)
        new_term = np.asarray(new_term, dtype=float)

        approx[~np.isfinite(approx)] = np.nan
        new_term[~np.isfinite(new_term)] = np.nan

        polynomial_values.append(approx)
        term_values.append(new_term)
        all_values.append(approx)

    valid_arrays = [
        values[np.isfinite(values)]
        for values in all_values
        if np.any(np.isfinite(values))
    ]

    if valid_arrays:
        valid = np.concatenate(valid_arrays)
        y_min = np.min(valid)
        y_max = np.max(valid)
        padding = max((y_max - y_min) * 0.08, 0.5)
    else:
        y_min = -1
        y_max = 1
        padding = 0.5

    figure = go.Figure()

    # Original function
    figure.add_trace(go.Scatter(
        x=x_values,
        y=actual_values,
        mode="lines",
        name="Original Function",
        line=dict(width=3, color="#38bdf8")
    ))

    # Current approximation with shaded area
    if polynomial_values:
        figure.add_trace(go.Scatter(
            x=x_values,
            y=polynomial_values[0],
            mode="lines",
            name="Current Approximation",
            line=dict(width=3, color="#a78bfa"),
            fill="tonexty",
            fillcolor="rgba(249, 115, 22, 0.20)"
        ))

        # New term
        figure.add_trace(go.Scatter(
            x=x_values,
            y=term_values[0],
            mode="lines",
            name="New Term",
            line=dict(width=2, color="#f97316", dash="dash")
        ))

    frames = []

    for index, step in enumerate(expansion_steps):

        frames.append(go.Frame(
            name=str(index),
            data=[
                go.Scatter(y=polynomial_values[index]),
                go.Scatter(y=term_values[index])
            ],
            traces=[1, 2]
        ))

    figure.frames = frames

    figure.update_layout(
        title="Taylor Series Term-by-Term Animation",
        xaxis_title="x",
        yaxis_title="f(x)",
        template="plotly_dark",
        hovermode="x unified",
        xaxis=dict(
            range=[center - 5, center + 5],
            autorange=False
        ),
        yaxis=dict(
            range=[y_min - padding, y_max + padding],
            autorange=False
        ),
        updatemenus=[
            dict(
                type="buttons",
                direction="left",
                x=0.1,
                y=1.18,
                bgcolor="#1e3a5f",
                bordercolor="#38bdf8",
                borderwidth=1,
                showactive=False,
                font=dict(
                    color="#ffffff",
                    size=13
                ),
                buttons=[
                    dict(
                        label="▶ Slow",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {"duration": 2000, "redraw": True},
                                "transition": {"duration": 300},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="▶ Normal",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {"duration": 1000, "redraw": True},
                                "transition": {"duration": 300},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="▶ Fast",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {"duration": 400, "redraw": True},
                                "transition": {"duration": 200},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="⏸ Pause",
                        method="animate",
                        args=[
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False},
                                "mode": "immediate",
                                "transition": {"duration": 0}
                            }
                        ]
                    )
                ]
            )
        ],
        sliders=[
            dict(
                active=0,
                steps=[
                    dict(
                        method="animate",
                        args=[
                            [str(index)],
                            {
                                "mode": "immediate",
                                "frame": {
                                    "duration": 0,
                                    "redraw": True
                                },
                                "transition": {"duration": 0}
                            }
                        ],
                        label=f"Step {index + 1}"
                    )
                    for index in range(len(expansion_steps))
                ]
            )
        ]
    )

    return figure
