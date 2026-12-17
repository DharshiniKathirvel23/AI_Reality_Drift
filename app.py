import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🤖 AI Reality Drift Detection System")

reference_file = st.file_uploader(
    "Upload Reference Dataset",
    type=["csv"]
)

current_file = st.file_uploader(
    "Upload Current Dataset",
    type=["csv"]
)

if reference_file is not None and current_file is not None:

    ref = pd.read_csv(reference_file)
    cur = pd.read_csv(current_file)

    reference_salary = ref["salary"].mean()
    current_salary = cur["salary"].mean()

    drift_percent = (
        (current_salary - reference_salary)
        / reference_salary
    ) * 100

    st.subheader("Dataset Analysis")

    st.write("Reference Average Salary:", round(reference_salary, 2))
    st.write("Current Average Salary:", round(current_salary, 2))
    st.write("Drift Percentage:", round(drift_percent, 2), "%")

    fig, ax = plt.subplots()

    ax.bar(
        ["Reference", "Current"],
        [reference_salary, current_salary]
    )

    ax.set_title("Reality Drift Detection")

    st.pyplot(fig)

    if drift_percent > 10:

        st.error("⚠️ Reality Drift Detected")

        st.subheader("AI Analysis")

        st.write(f"""
The current average salary is {round(drift_percent,2)}% higher than the reference dataset.

This indicates reality drift because salary values have changed significantly.

Recommendation:
- Update the reference dataset regularly.
- Retrain AI models using recent data.
- Monitor salary trends continuously.
        """)

    else:

        st.success("✅ No Significant Drift")

        st.subheader("AI Analysis")

        st.write("""
No significant reality drift detected.

The current data remains consistent with the reference dataset.
        """)