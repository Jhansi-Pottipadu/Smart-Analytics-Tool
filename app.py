import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Smart Analytics Tool")

uploaded_file = st.file_uploader("Upload a CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.header("Dataset Preview")
    st.dataframe(df.head())

    st.header("Missing Value Analysis")
    st.write(df.isnull().sum())

    st.header("Statistical Summary")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) > 0:

        st.header("Histogram")

        column1 = st.selectbox(
            "Select Column",
            numeric_cols
        )

        fig1 = px.histogram(df, x=column1)
        st.plotly_chart(fig1)

        st.header("Box Plot")

        column2 = st.selectbox(
            "Select Column for Box Plot",
            numeric_cols,
            key="box"
        )

        fig2 = px.box(df, y=column2)
        st.plotly_chart(fig2)

        if len(numeric_cols) >= 2:

            st.header("Scatter Plot")

            x_axis = st.selectbox(
                "Select X Axis",
                numeric_cols,
                key="x"
            )

            y_axis = st.selectbox(
                "Select Y Axis",
                numeric_cols,
                key="y"
            )

            fig3 = px.scatter(
                df,
                x=x_axis,
                y=y_axis
            )

            st.plotly_chart(fig3)