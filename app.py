import streamlit as st
import numpy as np
import pandas as pd

st.title("My First Slider App")

scale = st.slider("Pick a number", 0.0, 5.0, 1.0)

st.write("You picked:", scale)

uploaded_file = st.file_uploader("Upload a CSV File:", type = 'csv')

if uploaded_file is not None: 
    uploaded_file.seek(0)
    df = pd.read_csv(uploaded_file)
    st.write("Preview of data")
    st.dataframe(df.head())
    
    numerical_cols= df.select_dtypes(include="number").columns.tolist()
    y_col = st.selectbox("Which column do you wish to plot:", numerical_cols, key="col_picker")
    
    y_scaled = scale * df[y_col]
    df = pd.DataFrame({"Scaled": y_scaled
                  , "Orignial": df[y_col]})
    st.line_chart(df)

else: 
    x = np.linspace(0, 10, 50)
    y = np.sin(x)

    y_scaled = scale*y
    df = pd.DataFrame({"Scaled": y_scaled
                  , "Orignial": y})

    st.line_chart(df)
