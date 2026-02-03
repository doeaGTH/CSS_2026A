import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("ANIOBI DAVID EMMANUEL Research Profile Page")

# Collect basic information
name = "Mr. ANIOBI David Emmanuel"
field = "Computer Science"
institution = "North West University, Mahikeng, South Africa"

# Display basic profile information
st.header("Researcher Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Institution:** {institution}")

st.image(
    "data:image/jpeg;base64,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",
    caption="CodingClass2026 (doea)"
)


# Add a section for publications
st.header("ANIOBI Publications")
uploaded_file = st.file_uploader("Upload a CSV of Publications", type="csv")

if uploaded_file:
    publications = pd.read_csv(uploaded_file)
    st.dataframe(publications)

    # Add filtering for year or keyword
    keyword = st.text_input("Filter by keyword", "")
    if keyword:
        filtered = publications[
            publications.apply(lambda row: keyword.lower() in row.astype(str).str.lower().values, axis=1)
        ]
        st.write(f"Filtered Results for '{keyword}':")
        st.dataframe(filtered)
    else:
        st.write("Showing all publications")

# Add a section for visualizing publication trends
st.sidebar.header("Publication Trends")
if uploaded_file:
    if "Year" in publications.columns:
        year_counts = publications["Year"].value_counts().sort_index()
        st.bar_chart(year_counts)
    else:
        st.write("The CSV does not have a 'Year' column to visualize trends.")

# Add PUBLICATION Data Section
st.sidebar.header("Publications Records")

# Generate dummy data
#physics_data = pd.DataFrame({
 # "Energy (MeV)": [4.2, 1.5, 2.9, 3.4, 7.1],
 # "Date": pd.date_range(start="2024-01-01", periods=5),})

astronomy_data = pd.DataFrame({
    "Authors": ["Aniobi D.E., Tsav D. E.,  Aniobi P. N. and Zakka E. B. (2023)", "Zakka Benisemeni Esther, David Aniobi, Gloria Ngozi Jola & Rilwan Ali Zira (2023)", "ANIOBI, D. E. , ALU, E. S.,  and ADUWU J. A.  (2020)", "Alu E. S., Aniobi D. E., and Ijah S. T. (2017)", 
"David  Emmanuel  Aniobi  and  Esther  Samuel  Alu  (2016)"],
    "Publication Title": ["Naïve Bayes Based Diagnostic System for Ear, Nose and Throat (ENT) Diseases,", "Augmenting the FER2013 Dataset for Enhanced Facial Expression Recognition: A Comparative Study of Data Augmentation Techniques.", "Development of Expert System  framework  for  the  diagnosis  of  confusable  diseases using Neutrosophic-AHP Technique", "Mobile Expert System on Ferbrile Diseases", "Testing and Evaluation  of a Cloud Computing-based Mobile Learning App: Students’ Perspective"],
    "Brightness (Magnitude)": [-2.0, -4.6, -1.8, 0.2, -12.7],
})

#weather_data = pd.DataFrame({
#    "City": ["Cape Town", "London", "New York", "Tokyo", "Sydney"],
#    "Temperature (°C)": [25, 10, -3, 15, 30],
#    "Humidity (%)": [65, 70, 55, 80, 50],
#    "Recorded Date": pd.date_range(start="2024-01-01", periods=5),
#})

# Tabbed view for STEM data
st.sidebar.subheader("Publication Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["David publications"]
)

if data_option == "David publications":
    st.write("### David Publication Data")
    st.dataframe(astronomy_data)
    # Add widget to filter by Brightness
    brightness_filter = st.slider("Filter by Brightness (Magnitude)", -15.0, 5.0, (-15.0, 5.0))
    filtered_astronomy = astronomy_data[
        astronomy_data["Brightness (Magnitude)"].between(brightness_filter[0], brightness_filter[1])
    ]
    st.write(f"Filtered Results for Brightness Range {brightness_filter}:")
    st.dataframe(filtered_astronomy)



# Add a contact section
st.header("Contact Information")
email = "david.aniobi@gmail.com"
st.write(f"You can reach {name} at {email}.")