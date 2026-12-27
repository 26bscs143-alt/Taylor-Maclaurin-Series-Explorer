import sympy as sp
import streamlit as st
from math_engine import (
    calculate_series,
    get_expansion_steps,
    calculate_remainder_analysis,
    calculate_convergence_interval
)
from error_analysis import compare_values, compare_degrees

from visualization import (
    create_comparison_plot,
    create_error_plot,
    create_degree_comparison_plot,
    create_performance_plot,
    create_term_animation_plot
)

from performance_analysis import (
    measure_execution_time,
    get_complexity_description
)


st.set_page_config(
    page_title="Taylor & Maclaurin Explorer",
    page_icon="📐",
    layout="wide"
)


# Modern UI Design and Animations
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(
        135deg,
        #080d1a,
        #101a30,
        #111827,
        #080d1a
    );
    background-size: 300% 300%;
    animation: gradientMove 16s ease infinite;
}

/* Animated background */
@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Page entrance animation */
.block-container {
    animation: fadeIn 0.9s ease-in-out;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Main headings */
h1, h2, h3 {
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}

/* Paragraphs and captions */
p, label, .stCaption {
    color: #cbd5e1;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111c32,
        #0b1220
    );
    border-right: 1px solid rgba(148, 163, 184, 0.15);
}

/* Metric cards */
[data-testid="stMetric"] {
    background: rgba(30, 41, 59, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.2);
    padding: 18px;
    border-radius: 14px;
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #38bdf8;
    box-shadow: 0 8px 25px rgba(56, 189, 248, 0.12);
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    border: 1px solid #38bdf8;
    background: linear-gradient(90deg, #2563eb, #0ea5e9);
    color: white;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(14, 165, 233, 0.3);
    border-color: #7dd3fc;
}

/* Plotly Animation Button Hover Fix */
.updatemenu-button:hover rect {
    fill: #2563eb !important;
    stroke: #38bdf8 !important;
}

.updatemenu-button:hover text {
    fill: #ffffff !important;
}


/* Section separators */
hr {
    border-color: rgba(148, 163, 184, 0.2);
}

/* Input fields */
[data-baseweb="input"],
[data-baseweb="select"] {
    border-radius: 9px;
}

/* Success messages */
[data-testid="stAlert"] {
    border-radius: 12px;
}


/* Hero Header */
.hero-header {
    padding: 35px 30px;
    margin: 10px 0 30px 0;
    border-radius: 22px;
    background: linear-gradient(
        120deg,
        rgba(30, 64, 175, 0.25),
        rgba(14, 165, 233, 0.12),
        rgba(15, 23, 42, 0.65)
    );
    border: 1px solid rgba(56, 189, 248, 0.25);
    text-align: center;
    animation: heroReveal 1s ease;
}

@keyframes heroReveal {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.hero-tag {
    color: #38bdf8;
    font-size: 11px;
    letter-spacing: 4px;
    font-weight: 700;
    margin-bottom: 15px;
}

.hero-title {
    font-size: clamp(30px, 5vw, 48px) !important;
    line-height: 1.2 !important;
    margin: 0 !important;
    color: #f8fafc !important;
}

.hero-title span {
    display: block;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    background-clip: text;
    -webkit-background-clip: text;
    color: transparent;
}

.hero-subtitle {
    color: #cbd5e1;
    font-size: 15px;
    margin-top: 15px;
}

.hero-line {
    width: 90px;
    height: 3px;
    margin: 22px auto;
    border-radius: 10px;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
}

.hero-footer {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 22px;
    color: #94a3b8;
    font-size: 12px;
}



/* Professional Result Cards */
[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(30, 41, 59, 0.92),
        rgba(15, 23, 42, 0.92)
    );
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 16px;
    padding: 22px 20px;
    min-height: 115px;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.18);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 30px rgba(14, 165, 233, 0.16);
    border-color: #38bdf8;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
    font-size: 13px !important;
}

[data-testid="stMetricValue"] {
    color: #f8fafc !important;
    font-size: 25px !important;
    font-weight: 700 !important;
}


/* Mathematical Expansion Card */
.math-card {
    background: linear-gradient(
        120deg,
        rgba(30, 64, 175, 0.20),
        rgba(15, 23, 42, 0.85)
    );
    border: 1px solid rgba(129, 140, 248, 0.3);
    border-radius: 15px;
    padding: 18px 22px 10px 22px;
    margin-top: 12px;
}

.math-card-label {
    color: #38bdf8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.math-card-description {
    color: #cbd5e1;
    font-size: 13px;
    margin-top: 7px;
}

/* Graph Containers */
[data-testid="stPlotlyChart"] {
    background: rgba(15, 23, 42, 0.55);
    border: 1px solid rgba(56, 189, 248, 0.18);
    border-radius: 16px;
    padding: 10px;
    margin-top: 12px;
    transition: border-color 0.3s ease, transform 0.3s ease;
}

[data-testid="stPlotlyChart"]:hover {
    border-color: rgba(56, 189, 248, 0.65);
    transform: translateY(-3px);
}


/* Expansion Step Cards */
.step-card {
    background: linear-gradient(
        120deg,
        rgba(30, 41, 59, 0.85),
        rgba(15, 23, 42, 0.85)
    );
    border: 1px solid rgba(56, 189, 248, 0.20);
    border-left: 4px solid #38bdf8;
    border-radius: 12px;
    padding: 14px 18px;
    margin: 12px 0;
    animation: fadeIn 0.6s ease;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

.step-card:hover {
    transform: translateX(5px);
    border-color: #818cf8;
}

.step-number {
    color: #38bdf8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}


/* Error Bound Analysis Cards */
.analysis-card {
    background: linear-gradient(
        135deg,
        rgba(30, 41, 59, 0.9),
        rgba(15, 23, 42, 0.9)
    );
    border: 1px solid rgba(129, 140, 248, 0.25);
    border-radius: 14px;
    padding: 17px 20px;
    margin: 12px 0;
    animation: fadeIn 0.6s ease;
}

.analysis-label {
    color: #38bdf8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}

.analysis-value {
    color: #f8fafc;
    font-size: 19px;
    font-weight: 600;
}



/* Professional Data Tables */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(56, 189, 248, 0.22);
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
    animation: fadeIn 0.7s ease;
}


/* Performance Analysis */
.performance-heading {
    background: linear-gradient(
        90deg,
        rgba(37, 99, 235, 0.18),
        rgba(14, 165, 233, 0.06)
    );
    border-left: 4px solid #38bdf8;
    border-radius: 10px;
    padding: 15px 20px;
    margin: 15px 0;
}

.performance-heading h3 {
    margin: 0;
    color: #f8fafc !important;
}

.performance-heading p {
    margin: 5px 0 0 0;
    color: #94a3b8;
    font-size: 13px;
}



/* Complexity Information Card */
.complexity-card {
    background: linear-gradient(
        135deg,
        rgba(30, 41, 59, 0.9),
        rgba(15, 23, 42, 0.9)
    );
    border: 1px solid rgba(129, 140, 248, 0.25);
    border-radius: 15px;
    padding: 20px;
    margin-top: 12px;
    animation: fadeIn 0.7s ease;
}

.complexity-label {
    color: #818cf8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}

.complexity-text {
    color: #e2e8f0;
    font-size: 14px;
    line-height: 1.7;
}


</style>
""", unsafe_allow_html=True)



# Animated Hero Header
st.markdown("""
<div class="hero-header">
    <div class="hero-tag">MATHEMATICAL SIMULATION PLATFORM</div>
    <h1 class="hero-title">
        Taylor &amp; Maclaurin
        <span>Series Explorer</span>
    </h1>
    <p class="hero-subtitle">
        An Interactive Mathematical Approximation Platform
    </p>
    <div class="hero-line"></div>
    <div class="hero-footer">
        <span>📐 Advanced Calculus</span>
        <span>⚡ Real-time Approximation</span>
        <span>📊 Numerical Analysis</span>
    </div>
</div>
""", unsafe_allow_html=True)




# Sidebar Settings

st.sidebar.title("Simulation Settings")

series_type = st.sidebar.selectbox(
    "Series Type",
    ["Maclaurin", "Taylor"]
)

if series_type == "Maclaurin":
    center = 0.0

    st.sidebar.number_input(
        "Expansion Center",
        value=0.0,
        disabled=True
    )

else:
    center = st.sidebar.slider(
        "Expansion Center",
        min_value=-10.0,
        max_value=10.0,
        value=0.0,
        step=0.1
    )

with st.sidebar.form("simulation_settings"):

    function_name = st.selectbox(
        "Select Function",
        [
            "sin(x)",
            "cos(x)",
            "exp(x)",
            "log(1+x)",
            "sqrt(1+x)",
            "1/(1-x)"
        ]
    )

    degree = st.slider(
        "Polynomial Degree",
        min_value=1,
        max_value=20,
        value=5
    )

    x_value = st.number_input(
        "Test x Value",
        value=1.0,
        step=0.5
    )

    generate = st.form_submit_button(
        "Generate Approximation",
        type="primary",
        use_container_width=True
    )

# Generate Approximation
if generate:

    try:
        result = calculate_series(
            function_name,
            center,
            degree,
            series_type
        )

        result["function_name"] = function_name

        st.session_state["result"] = result
        st.session_state["x_value"] = x_value
        st.session_state["scroll_to_results"] = True
        st.session_state["scroll_counter"] = (
            st.session_state.get("scroll_counter", 0) + 1
)

    except Exception as error:
        st.error(f"Calculation failed: {error}")


# Display Results
if "result" in st.session_state:
    
    # Auto Scroll Target
    st.markdown(
        '<div id="results-anchor"></div>',
        unsafe_allow_html=True
    )    
    
# Automatic Scroll to New Results
    if st.session_state.get("scroll_to_results", False):

        scroll_id = st.session_state.get("scroll_counter", 0)

        st.components.v1.html(
            f"""
            <script>
                const scrollId = {scroll_id};

                setTimeout(function() {{

                    const target =
                        window.parent.document.getElementById(
                            "results-anchor"
                        );

                    if (target) {{
                        target.scrollIntoView({{
                            behavior: "smooth",
                            block: "start"
                        }});
                    }}

                }}, 600);
            </script>
            """,
            height=0
        )

        st.session_state["scroll_to_results"] = False
    

    result = st.session_state["result"]

    st.divider()

    # Result Overview
    col1, col2, col3 = st.columns(3)

    col1.metric("Series Type", result["type"])
    col2.metric("Polynomial Degree", result["degree"])
    col3.metric("Expansion Center", result["center"])


    
    # Mathematical Expansion
    st.subheader("Mathematical Expansion")

    st.markdown("""
    <div class="math-card">
        <div class="math-card-label">GENERATED SERIES POLYNOMIAL</div>
        <div class="math-card-description">
            Your calculated Taylor / Maclaurin approximation
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.latex(
        f"P(x) = {sp.latex(result['polynomial'])}"
    )

    
        # Convergence Interval Analysis
    if result["function_name"] in ["log(1+x)", "1/(1-x)"]:

        st.divider()
        st.subheader("Convergence Interval Analysis")

        try:
            interval = calculate_convergence_interval(
                result["function_name"],
                result["center"],
                result["type"]
            )

            left_bracket = (
                "[" if interval["left_inclusive"] else "("
            )

            right_bracket = (
                "]" if interval["right_inclusive"] else ")"
            )

            st.markdown("**Convergence Interval**")

            st.latex(
                rf"{left_bracket}{interval['left']}, "
                rf"{interval['right']}{right_bracket}"
            )

            st.caption(
                "The interval shows where the selected Taylor or "
                "Maclaurin series converges."
            )

        except Exception as error:
            st.warning(f"Convergence analysis unavailable: {error}")


    # Function Comparison
    st.subheader("Function Comparison")

    figure = create_comparison_plot(
        result["function"],
        result["polynomial"],
        result["center"]
    )

    st.plotly_chart(figure, use_container_width=True)
    
    
    


    # Approximation Error Graph
    st.subheader("Approximation Error Graph")

    error_figure = create_error_plot(
        result["function"],
        result["polynomial"],
        result["center"]
    )

    st.plotly_chart(error_figure, use_container_width=True)


           # Degree Comparison
    st.subheader("Polynomial Degree Comparison")

    degree_figure = create_degree_comparison_plot(
        result["function"],
        result["center"]
    )

    st.plotly_chart(degree_figure, use_container_width=True)
    


    # Approximation Error Values
    st.subheader("Approximation Error")

    try:
        errors = compare_values(
            result["function"],
            result["polynomial"],
            x_value
        )

        error_col1, error_col2 = st.columns(2)

        with error_col1:
            st.metric(
                label="Absolute Error",
                value=f"{errors['absolute_error']:.8f}",
                help="Difference between actual and approximate values"
            )

        with error_col2:
            if errors["percentage_error"] is not None:
                st.metric(
                    label="Percentage Error",
                    value=f"{errors['percentage_error']:.6f}%",
                    help="Approximation error expressed as a percentage"
                )
            else:
                st.info(
                    "Percentage Error: Undefined "
                    "(actual value is zero)"
                )

        st.caption(f"Approximation evaluated at x = {x_value}")

    except Exception as error:
        st.warning(f"Error calculation unavailable: {error}")

        # Step-by-Step Series Expansion
    st.divider()

    st.subheader("Step-by-Step Series Expansion")

    expansion_steps = get_expansion_steps(
    result["polynomial"],
    result["center"]
)

    # Term-by-Term Approximation
    st.divider()

    st.subheader("Term-by-Term Approximation")

    for step in expansion_steps:
        st.markdown(f"**Expansion Step {step['Step']}**")
        st.latex(
            f"P_{step['Step']}(x) = {sp.latex(step['Polynomial'])}"
        )

    # Animated Term-by-Term Graph
    st.divider()

    st.subheader("Interactive Term-by-Term Animation")

    animation_figure = create_term_animation_plot(
        result["function"],
        expansion_steps,
        result["center"]
    )

    st.plotly_chart(
        animation_figure,
        use_container_width=True
    )

    # Original Step-by-Step Term Display
    for step in expansion_steps:
        st.markdown(
            f"""
            <div class="step-card">
                <div class="step-number">
                    EXPANSION STEP {step['Step']}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.latex(step["Term"])

        # Taylor Remainder and Error Bound Analysis
    st.divider()

    st.subheader("Taylor Remainder and Error Bound Analysis")

    try:
        remainder_results = calculate_remainder_analysis(
            result["function"],
            result["polynomial"],
            result["center"],
            result["degree"],
            x_value
        )


        st.markdown(f"""
        <div class="analysis-card">
            <div class="analysis-label">ORIGINAL FUNCTION VALUE</div>
            <div class="analysis-value">{remainder_results["actual_value"]:.10f}</div>
        </div>
        <div class="analysis-card">
            <div class="analysis-label">TAYLOR POLYNOMIAL APPROXIMATION</div>
            <div class="analysis-value">{remainder_results["approximate_value"]:.10f}</div>
        </div>
        <div class="analysis-card">
            <div class="analysis-label">ACTUAL APPROXIMATION ERROR</div>
            <div class="analysis-value">{remainder_results["actual_error"]:.10f}</div>
        </div>
        """, unsafe_allow_html=True)


        st.markdown("**Taylor Remainder**")
        st.latex(
            f"R_n(x) = {sp.latex(remainder_results['remainder'])}"
        )

        if remainder_results["error_bound"] is not None:
            st.markdown("**Lagrange Error Bound**")
            st.write(remainder_results["error_bound"])

            if (
                remainder_results["actual_error"]
                <= remainder_results["error_bound"] + 1e-10
            ):
                st.success("The actual error is within the calculated bound.")
            else:
                st.warning(
                    "The calculated bound does not contain the actual error. "
                    "Check the function domain and expansion interval."
                )
        else:
            st.info(
                "A theoretical error bound could not be calculated "
                "for this interval."
            )

    except Exception as error:
        st.warning(f"Remainder analysis unavailable: {error}")
    
    
        # Numerical Accuracy Comparison
    st.divider()

    st.subheader("📊 Numerical Accuracy Comparison")

    st.caption(
        "Compare approximation results and errors across different polynomial degrees."
    )

    try:
        degree_results = compare_degrees(
            result["function"],
            result["center"],
            x_value
        )

        st.dataframe(
            degree_results,
            use_container_width=True,
            hide_index=True
        )

    except Exception as error:
        st.warning(f"Accuracy comparison unavailable: {error}")


# Performance Analysis
    st.divider()


    st.markdown("""
    <div class="performance-heading">
        <h3>⚡ Performance Analysis</h3>
        <p>Execution time and computational performance across polynomial degrees.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Run Performance Benchmark", type="secondary"):

        performance_degrees = [1, 3, 5, 7, 10, 15, 20]

        try:
            with st.spinner("Measuring polynomial performance..."):

                performance_results = measure_execution_time(
                    result["function"],
                    result["center"],
                    performance_degrees
                )

            st.dataframe(
                performance_results,
                use_container_width=True,
                hide_index=True
            )

            performance_figure = create_performance_plot(
                performance_results
            )

            st.plotly_chart(
                performance_figure,
                use_container_width=True
            )

        except Exception as error:
            st.warning(f"Performance analysis unavailable: {error}")


    
    # Theoretical Time Complexity
    st.divider()

    st.subheader("🧠 Theoretical Time Complexity")

    complexity_info = get_complexity_description()

    st.markdown(f"""
    <div class="complexity-card">
        <div class="complexity-label">ANALYSIS</div>
        <div class="complexity-text">{complexity_info['Analysis']}</div>
        <br>
        <div class="complexity-label">INPUT SIZE</div>
        <div class="complexity-text">{complexity_info['Input Size']}</div>
        <br>
        <div class="complexity-label">THEORETICAL NOTE</div>
        <div class="complexity-text">{complexity_info['Theoretical Note']}</div>
    </div>
    """, unsafe_allow_html=True)



else:

    st.info(
        "Configure the settings in the sidebar and click Generate Approximation."
    )

