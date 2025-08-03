import pandas as pd
import streamlit as st

# Load datasets
students = pd.read_csv(r'D:\personal projects(stuble)\student.csv')
teachers = pd.read_csv(r'D:\personal projects(stuble)\teachers.csv')

st.set_page_config(page_title="STUBLE", page_icon="🎓")

st.title("🎓 STUBLE")

st.write("Find teachers based on your research domain of interest.")

# Dropdown for Research Domain - from student dataset
all_domains = students['Research_Domain'].unique()
selected_domain = st.selectbox("Select your Research Domain", sorted(all_domains))

# Search button
if st.button("Find Teachers"):
    matching_teachers = teachers[teachers['Research_Domain'].str.contains(selected_domain, case=False, na=False)]
    
    if not matching_teachers.empty:
        st.success(f"Found {len(matching_teachers)} teacher(s) in '{selected_domain}' domain:")
        # Add a column for the meeting hyperlink
        matching_teachers['Apply for Meeting'] = matching_teachers.apply(
            lambda row: f'<a href="https://example.com/meeting?teacher_id={row.name}" target="_blank">Apply</a>', axis=1)
        # Display DataFrame with HTML links
        st.markdown(matching_teachers.to_html(escape=False, index=False), unsafe_allow_html=True)
    else:
        st.error(f"No teachers found in '{selected_domain}' domain.")