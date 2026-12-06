import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Knitted Fabric GSM Estimator",
    page_icon="🧶",
    layout="centered"
)

st.title("🧶 Knitted Fabric GSM Estimator")
st.caption(
    "AI234 Capstone Project | Roll No. 25TE033 | "
    "Department of Textile Engineering, MUET Jamshoro"
)

st.write(
    "Estimate knitted fabric GSM from yarn count, stitch length, "
    "wales per inch, and courses per inch."
)

with st.sidebar:
    st.header("Input Parameters")

    count_system = st.selectbox(
        "Yarn count system",
        ["Ne (English cotton count)", "Tex"]
    )

    if count_system.startswith("Ne"):
        yarn_count_ne = st.number_input(
            "Yarn count (Ne)",
            min_value=1.0,
            value=30.0,
            step=0.5
        )
        tex = 590.5 / yarn_count_ne
    else:
        tex = st.number_input(
            "Yarn count (Tex)",
            min_value=1.0,
            value=19.7,
            step=0.5
        )
        yarn_count_ne = 590.5 / tex

    stitch_length = st.number_input(
        "Stitch length (mm)",
        min_value=0.5,
        value=3.5,
        step=0.1
    )

    wpi = st.number_input(
        "Wales per inch (WPI)",
        min_value=1.0,
        value=30.0,
        step=1.0
    )

    cpi = st.number_input(
        "Courses per inch (CPI)",
        min_value=1.0,
        value=45.0,
        step=1.0
    )

# Validation
if tex <= 0 or stitch_length <= 0 or wpi <= 0 or cpi <= 0:
    st.error("All inputs must be greater than zero.")
    st.stop()

# GSM calculation
gsm = (cpi * wpi * stitch_length * tex) / 645.16

# Simple weight category for knitted fabric
if gsm < 150:
    category = "Light-weight knitted fabric"
elif gsm < 250:
    category = "Medium-weight knitted fabric"
else:
    category = "Heavy-weight knitted fabric"

st.subheader("Result")

col1, col2 = st.columns(2)
with col1:
    st.metric("Estimated GSM", f"{gsm:.1f} g/m²")
with col2:
    st.metric("Equivalent Tex", f"{tex:.2f} Tex")

st.info(f"Fabric category: **{category}**")

st.subheader("Calculation")
st.latex(r"GSM = \frac{CPI \times WPI \times SL \times Tex}{645.16}")
st.write(
    f"GSM = ({cpi:.1f} × {wpi:.1f} × {stitch_length:.2f} × {tex:.2f}) "
    f"/ 645.16 = **{gsm:.1f} g/m²**"
)

st.subheader("Sensitivity: Stitch Length vs GSM")

factors = [-0.2, -0.1, 0.0, 0.1, 0.2]
sl_values = [max(0.5, stitch_length * (1 + f)) for f in factors]
gsm_values = [(cpi * wpi * sl * tex) / 645.16 for sl in sl_values]

sensitivity_df = pd.DataFrame({
    "Stitch length (mm)": sl_values,
    "Estimated GSM": gsm_values
})

st.line_chart(sensitivity_df.set_index("Stitch length (mm)"))
st.dataframe(sensitivity_df, use_container_width=True)

st.subheader("Quick Comparison Table")
st.dataframe(
    pd.DataFrame({
        "Parameter": ["Yarn count (Ne)", "Yarn count (Tex)", "Stitch length", "WPI", "CPI", "Estimated GSM"],
        "Value": [f"{yarn_count_ne:.2f}", f"{tex:.2f}", f"{stitch_length:.2f} mm", f"{wpi:.1f}", f"{cpi:.1f}", f"{gsm:.1f} g/m²"]
    }),
    use_container_width=True
)

st.markdown("### Limitations & Responsible Use")
st.warning(
    "This app is an educational estimator based on standard knitted-fabric GSM formula. "
    "Actual GSM may vary with yarn type, machine gauge, relaxation, shrinkage, dyeing, "
    "finishing, and measurement errors. Use it for learning and preliminary estimation only, "
    "not as a substitute for laboratory testing or production quality control."
)
