import streamlit as st
import pandas as pd
import ast

st.set_page_config(
    page_title="CEREBRO - Academic Procrastination",
    page_icon="🎓",
    layout="wide"
)

df = pd.read_csv("final_student_reports.csv")
history = pd.read_csv("student_activity_history.csv")

def convert_to_list(value):
    if isinstance(value, list):
        return value
    try:
        return ast.literal_eval(value)
    except:
        return [str(value)]

df["detected_patterns"] = df["detected_patterns"].apply(convert_to_list)

st.title("🎓 Academic Procrastination Analyzer")

st.write(
    "A sequence-based academic behavior analyzer that detects "
    "procrastination patterns from student activity history "
    "and provides evidence-based explanations."
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Students Analyzed",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "Assessment Types",
        f"{history['id_assessment'].nunique():,}"
    )

with col3:
    st.metric(
        "Submission Records",
        f"{len(history):,}"
    )

with col4:
    st.metric(
        "Pattern Types",
        "5"
    )

st.success(
    f"Dataset loaded successfully: {len(df):,} students"
)

st.subheader("🔎 Analyze Student")

student_id = st.number_input(
    "Enter Student ID",
    min_value=1,
    step=1
)

if st.button("Analyze Student"):

    result = df[df["id_student"] == student_id]

    if result.empty:

        st.error(
            f"Student {student_id} not found."
        )

    else:

        row = result.iloc[0]

        st.success(
            f"Student {student_id} found!"
        )

        st.subheader("📊 Student Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Assessments",
                int(row["total_assessments"])
            )

        with col2:
            st.metric(
                "Last-Minute %",
                f'{row["last_minute_percentage"]:.0f}%'
            )

        with col3:
            st.metric(
                "Patterns Detected",
                len(row["detected_patterns"])
            )

        st.subheader("⚠️ Patterns Detected")

        if len(row["detected_patterns"]) == 0:

            st.success(
                "No strong procrastination pattern detected."
            )

        else:

            for pattern in row["detected_patterns"]:

                st.warning(
                    f"⚠️ {pattern}"
                )

        st.subheader("📈 Activity Evidence")

        col4, col5 = st.columns(2)

        with col4:
            st.metric(
                "Final 7-Day Activity",
                f'{row["avg_late_7_ratio"] * 100:.1f}%'
            )

        with col5:
            st.metric(
                "Final 3-Day Activity",
                f'{row["avg_late_3_ratio"] * 100:.1f}%'
            )

        st.subheader("💡 Why was this detected?")

        if row["last_minute_percentage"] >= 50:

            st.info(
                f'{int(row["last_minute_count"])} out of '
                f'{int(row["total_assessments"])} assessments '
                f'({row["last_minute_percentage"]:.0f}%) '
                f'were completed within 2 days of the deadline.'
            )

        if row["repeated_postponement_count"] > 0:

            st.info(
                f'Repeated near-deadline submission behavior '
                f'was observed across '
                f'{int(row["repeated_postponement_count"])} '
                f'assessment transitions.'
            )

        if row["increasing_delay_count"] > 0:

            st.info(
                f'Submission timing moved closer to deadlines '
                f'in {int(row["increasing_delay_count"])} '
                f'assessment transitions.'
            )

        if row["avg_late_3_ratio"] >= 0.20:

            st.info(
                "A noticeable concentration of activity "
                "was observed during the final 3 days."
            )

        elif row["avg_late_7_ratio"] >= 0.40:

            st.info(
                "A noticeable concentration of activity "
                "was observed during the final 7 days."
            )

        else:

            st.info(
                "Activity was not strongly concentrated "
                "during the final few days."
            )

        st.subheader("🕒 Chronological Activity History")

        student_history = history[
            history["id_student"] == student_id
        ].copy()

        if not student_history.empty:

            student_history = student_history.sort_values(
                by="deadline"
            )

            timeline_columns = [
                "id_assessment",
                "deadline",
                "date_submitted",
                "days_before_deadline",
                "previous_days_before_deadline",
                "delay_change"
            ]

            available_columns = [
                col
                for col in timeline_columns
                if col in student_history.columns
            ]

            st.dataframe(
                student_history[available_columns],
                use_container_width=True,
                hide_index=True
            )

            st.subheader("📈 Submission Timing Trend")

            chart_data = student_history[
                ["id_assessment", "days_before_deadline"]
            ].copy()

            chart_data = chart_data.set_index(
                "id_assessment"
            )

            st.line_chart(
                chart_data,
                use_container_width=True
            )

        else:

            st.info(
                "No chronological history available "
                "for this student."
            )

        st.subheader("🎯 Overall Status")

        pattern_count = len(
            row["detected_patterns"]
        )

        if pattern_count >= 2:

            st.error(
                "Procrastination patterns detected"
            )

        elif pattern_count == 1:

            st.warning(
                "A possible procrastination pattern detected"
            )

        else:

            st.success(
                "No strong procrastination pattern detected"
            )