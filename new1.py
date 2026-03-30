import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
st.title("🤩Student Marks Analysis Dashboard🤩")
data = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Math": [85, 90, None, 92, 88],
    "Science": [88, 85, 82, None, 85],
    "English": [82, None, 75, 95, 80]
}
df = pd.DataFrame(data)
st.header("📈Raw Data📊")
st.write(df)
#Filling missing values
df.fillna(df.mean(numeric_only=True), inplace=True)
st.subheader("📈Data after handling missing values📊")
st.write(df)
df['Total']=df['Math']+df['Science']+df['English']
df['Average']=df['Total']/3
st.subheader("Data with Total and Average Marks")
st.write(df)

topper=df.loc[df['Average'].idxmax()]
st.success(f"Topper: {topper['name']} with average marks {topper['Average']:.2f}")

st.subheader("📈Total ScoreCard📊")
fig=plt.figure(figsize=(10,6))
plt.bar(df['name'], df['Total'], color='skyblue')
plt.xlabel('Students')
plt.ylabel('Total Marks')
plt.title('Total Marks of Students')
st.pyplot(fig)