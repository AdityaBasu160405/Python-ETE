from __future__ import annotations

import sqlite3
from io import StringIO
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st


APP_DIR = Path(__file__).resolve().parent
CSV_PATH = APP_DIR / "StudentPerformanceFactors.csv"
DB_PATH = APP_DIR / "student_performance.db"
FILTER_COLUMNS = [
    "Gender",
    "Parental_Involvement",
    "Access_to_Resources",
    "Motivation_Level",
]
EDITABLE_COLUMNS = [
    "Gender",
    "Age",
    "Hours_Studied",
    "Attendance",
    "Exam_Score",
]


@st.cache_data
def load_data() -> tuple[pd.DataFrame, pd.Series]:
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"Dataset not found: {CSV_PATH}")

    data = pd.read_csv(CSV_PATH)
    missing_before = data.isna().sum()
    for column in data.columns:
        if data[column].isna().any():
            if pd.api.types.is_numeric_dtype(data[column]):
                fill_value = data[column].median()
            else:
                modes = data[column].mode(dropna=True)
                fill_value = modes.iloc[0] if not modes.empty else "Unknown"
            data[column] = data[column].fillna(fill_value)

    data["Study_Efficiency"] = np.divide(
        data["Exam_Score"],
        data["Hours_Studied"],
        out=np.zeros(len(data), dtype=float),
        where=data["Hours_Studied"].to_numpy() != 0,
    )
    data["Performance_Category"] = np.select(
        [
            data["Exam_Score"] >= 80,
            data["Exam_Score"].between(60, 79, inclusive="both"),
        ],
        ["Excellent", "Good"],
        default="Needs Improvement",
    )
    return data, missing_before


def create_database(data: pd.DataFrame) -> None:
    column_definitions = []
    for column in data.columns:
        if column in {"Study_Efficiency", "Performance_Category"}:
            continue
        sql_type = (
            "INTEGER"
            if pd.api.types.is_integer_dtype(data[column])
            else "REAL"
            if pd.api.types.is_float_dtype(data[column])
            else "TEXT"
        )
        column_definitions.append(f'"{column}" {sql_type}')

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS student "
            "(Student_ID INTEGER PRIMARY KEY AUTOINCREMENT, Age INTEGER, "
            + ", ".join(column_definitions)
            + ")"
        )
        row_count = connection.execute(
            "SELECT COUNT(*) FROM student"
        ).fetchone()[0]
        if row_count == 0:
            columns = [
                column
                for column in data.columns
                if column not in {"Study_Efficiency", "Performance_Category"}
            ]
            quoted_columns = ", ".join(f'"{column}"' for column in columns)
            placeholders = ", ".join("?" for _ in columns)
            values = [
                tuple(None if pd.isna(value) else value for value in row)
                for row in data[columns].itertuples(index=False, name=None)
            ]
            connection.executemany(
                f"INSERT INTO student ({quoted_columns}) VALUES ({placeholders})",
                values,
            )


def get_student_records() -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as connection:
        return pd.read_sql_query("SELECT * FROM student ORDER BY Student_ID", connection)


def flash(message: str) -> None:
    """Store a message so it survives st.rerun()."""
    st.session_state["flash_message"] = message


def render_chart(figure: plt.Figure) -> None:
    st.pyplot(figure)
    plt.close(figure)


st.set_page_config(page_title="Student Performance Analytics", layout="wide")
st.title("Student Performance Analytics and Management System")

try:
    df, missing_before = load_data()
    create_database(df)
except (FileNotFoundError, pd.errors.ParserError, sqlite3.Error) as error:
    st.error(f"Unable to load the dataset or initialize the database: {error}")
    st.stop()

with st.expander("Dataset overview and NumPy/Pandas analysis", expanded=True):
    st.subheader("First 10 student records")
    st.dataframe(df.head(10), width="stretch")

    info_buffer = StringIO()
    df.info(buf=info_buffer)
    st.subheader("Dataset information")
    st.code(info_buffer.getvalue(), language="text")

    st.subheader("Missing values")
    st.write(
        {
            "Missing values before handling": int(missing_before.sum()),
            "Missing values after handling": int(df.isna().sum().sum()),
            "Columns with missing values": {
                column: int(count)
                for column, count in missing_before.items()
                if count > 0
            },
            "Handling": "Numeric values filled with the column median; "
            "categorical values filled with the most frequent value.",
        }
    )

    scores = df["Exam_Score"].to_numpy(dtype=float)
    study_hours = df["Hours_Studied"].to_numpy(dtype=float)
    metric_columns = st.columns(4)
    metric_columns[0].metric("Mean exam score", f"{np.mean(scores):.2f}")
    metric_columns[1].metric("Median exam score", f"{np.median(scores):.2f}")
    metric_columns[2].metric("Score standard deviation", f"{np.std(scores):.2f}")
    metric_columns[3].metric(
        "Students scoring above 80", f"{np.count_nonzero(scores > 80):,}"
    )
    st.write(
        f"Hours studied range: {np.min(study_hours):.0f} to "
        f"{np.max(study_hours):.0f}"
    )
    st.write("The `Study_Efficiency` and `Performance_Category` columns are included above.")

max_exam_score = max(100, int(df["Exam_Score"].max()))

st.header("Interactive performance dashboard")
filter_columns = st.columns(4)
filtered_df = df.copy()
for column, container in zip(FILTER_COLUMNS, filter_columns):
    choices = sorted(df[column].dropna().unique().tolist())
    selected = container.multiselect(
        column.replace("_", " "),
        options=choices,
        default=choices,
        key=f"filter_{column}",
    )
    filtered_df = filtered_df[filtered_df[column].isin(selected)]

summary_columns = st.columns(3)
if filtered_df.empty:
    for container, label in zip(
        summary_columns,
        ["Average exam score", "Average attendance", "Average study hours"],
    ):
        container.metric(label, "No matching records")
else:
    summary_columns[0].metric(
        "Average exam score", f"{filtered_df['Exam_Score'].mean():.2f}"
    )
    summary_columns[1].metric(
        "Average attendance", f"{filtered_df['Attendance'].mean():.2f}%"
    )
    summary_columns[2].metric(
        "Average study hours", f"{filtered_df['Hours_Studied'].mean():.2f}"
    )

st.caption(f"{len(filtered_df):,} of {len(df):,} source records match the filters.")
if not filtered_df.empty:
    chart_columns = st.columns(2)
    with chart_columns[0]:
        st.subheader("Average exam score by gender")
        gender_scores = filtered_df.groupby("Gender")["Exam_Score"].mean()
        figure, axis = plt.subplots()
        gender_scores.plot(kind="bar", ax=axis, color="steelblue")
        axis.set_ylabel("Average exam score")
        axis.set_xlabel("Gender")
        axis.set_ylim(bottom=0)
        figure.tight_layout()
        render_chart(figure)

    with chart_columns[1]:
        st.subheader("Performance category distribution")
        category_counts = filtered_df["Performance_Category"].value_counts()
        figure, axis = plt.subplots()
        axis.pie(
            category_counts.values,
            labels=category_counts.index,
            autopct="%1.1f%%",
            startangle=90,
        )
        axis.axis("equal")
        figure.tight_layout()
        render_chart(figure)

    with chart_columns[0]:
        st.subheader("Distribution of exam scores")
        figure, axis = plt.subplots()
        axis.hist(filtered_df["Exam_Score"], bins=15, color="cornflowerblue", edgecolor="white")
        axis.set_xlabel("Exam score")
        axis.set_ylabel("Number of students")
        figure.tight_layout()
        render_chart(figure)

    with chart_columns[1]:
        st.subheader("Study hours and exam scores")
        figure, axis = plt.subplots()
        axis.scatter(
            filtered_df["Hours_Studied"],
            filtered_df["Exam_Score"],
            alpha=0.5,
            color="darkorange",
        )
        axis.set_xlabel("Hours studied")
        axis.set_ylabel("Exam score")
        figure.tight_layout()
        render_chart(figure)
else:
    st.info("No records match the selected filters. Adjust the filters to view charts.")

st.subheader("Average exam score by parental involvement")
parental_summary = (
    filtered_df.groupby("Parental_Involvement", as_index=False)["Exam_Score"]
    .mean()
    .rename(columns={"Exam_Score": "Average_Exam_Score"})
)
st.dataframe(parental_summary, width="stretch")
st.download_button(
    "Download filtered records as CSV",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="filtered_student_records.csv",
    mime="text/csv",
    disabled=filtered_df.empty,
)

st.header("Student records database")
if "flash_message" in st.session_state:
    st.success(st.session_state.pop("flash_message"))
st.caption(
    "Source CSV rows are imported the first time the database is empty. "
    "Age is available for records added in the app because it is not present in the CSV."
)
database_records = get_student_records()
st.subheader("Records in SQLite")
st.dataframe(database_records, width="stretch", hide_index=True)

with st.expander("Search by Student ID"):
    search_id = st.number_input("Student ID", min_value=1, step=1, key="search_id")
    if st.button("Search student"):
        with sqlite3.connect(DB_PATH) as connection:
            result = pd.read_sql_query(
                "SELECT * FROM student WHERE Student_ID = ?",
                connection,
                params=(int(search_id),),
            )
        if result.empty:
            st.warning(f"No student found with ID {int(search_id)}.")
        else:
            st.dataframe(result, width="stretch", hide_index=True)

with st.expander("Add a student record"):
    with st.form("create_student_form"):
        new_gender = st.selectbox("Gender", ["Female", "Male"])
        new_age = st.number_input("Age", min_value=1, max_value=120, value=18)
        new_hours = st.number_input("Hours studied", min_value=0, max_value=168, value=1)
        new_attendance = st.number_input(
            "Attendance (%)", min_value=0, max_value=100, value=75
        )
        new_score = st.number_input(
            "Exam score", min_value=0, max_value=max_exam_score, value=60
        )
        create_submitted = st.form_submit_button("Add student")
    if create_submitted:
        with sqlite3.connect(DB_PATH) as connection:
            cursor = connection.execute(
                "INSERT INTO student (Gender, Age, Hours_Studied, Attendance, Exam_Score) "
                "VALUES (?, ?, ?, ?, ?)",
                (
                    new_gender,
                    int(new_age),
                    int(new_hours),
                    int(new_attendance),
                    int(new_score),
                ),
            )
            flash(f"Student added with ID {cursor.lastrowid}.")
        st.rerun()

database_records = get_student_records()
if not database_records.empty:
    student_ids = database_records["Student_ID"].astype(int).tolist()
    with st.expander("Update a student record"):
        selected_id = st.selectbox("Student ID to update", student_ids, key="update_id")
        selected_record = database_records.loc[
            database_records["Student_ID"] == selected_id
        ].iloc[0]
        with st.form("update_student_form"):
            updated_gender = st.selectbox(
                "Gender",
                ["Female", "Male"],
                index=0 if selected_record["Gender"] == "Female" else 1,
                key=f"updated_gender_{selected_id}",
            )
            age_value = selected_record["Age"]
            updated_age = st.number_input(
                "Age",
                min_value=1,
                max_value=120,
                value=int(age_value) if pd.notna(age_value) else 18,
                key=f"updated_age_{selected_id}",
            )
            updated_hours = st.number_input(
                "Hours studied",
                min_value=0,
                max_value=168,
                value=int(selected_record["Hours_Studied"]),
                key=f"updated_hours_{selected_id}",
            )
            updated_attendance = st.number_input(
                "Attendance (%)",
                min_value=0,
                max_value=100,
                value=int(selected_record["Attendance"]),
                key=f"updated_attendance_{selected_id}",
            )
            updated_score = st.number_input(
                "Exam score",
                min_value=0,
                max_value=max_exam_score,
                value=int(selected_record["Exam_Score"]),
                key=f"updated_score_{selected_id}",
            )
            update_submitted = st.form_submit_button("Update student")
        if update_submitted:
            with sqlite3.connect(DB_PATH) as connection:
                connection.execute(
                    "UPDATE student SET Gender = ?, Age = ?, Hours_Studied = ?, "
                    "Attendance = ?, Exam_Score = ? WHERE Student_ID = ?",
                    (
                        updated_gender,
                        int(updated_age),
                        int(updated_hours),
                        int(updated_attendance),
                        int(updated_score),
                        int(selected_id),
                    ),
                )
            flash(f"Student {selected_id} updated.")
            st.rerun()

    with st.expander("Delete a student record"):
        delete_id = st.selectbox("Student ID to delete", student_ids, key="delete_id")
        st.dataframe(
            database_records.loc[database_records["Student_ID"] == delete_id],
            width="stretch",
            hide_index=True,
        )
        confirm_delete = st.checkbox(
            f"I confirm deleting student {delete_id}", key="confirm_delete"
        )
        if st.button("Delete student", disabled=not confirm_delete):
            with sqlite3.connect(DB_PATH) as connection:
                connection.execute(
                    "DELETE FROM student WHERE Student_ID = ?", (int(delete_id),)
                )
            flash(f"Student {delete_id} deleted.")
            del st.session_state["confirm_delete"]
            st.rerun()
