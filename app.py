import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MastCell Dynamics",
    page_icon="🧬",
    layout="wide"
)

st.title("MastCell Dynamics")
st.caption("An exploratory research workspace for systemic mastocytosis")

st.info(
    "Research prototype only. This application is not a diagnostic, "
    "prognostic, or treatment tool. Do not enter identifiable patient information."
)

st.header("Project question")
st.write(
    "Can integrated biological measurements help distinguish mast-cell "
    "burden from mast-cell activation while preserving biological meaning "
    "and making uncertainty visible?"
)

tab1, tab2, tab3 = st.tabs([
    "Research overview",
    "Dataset register",
    "Evidence and limitations"
])

with tab1:
    st.subheader("Two different biological questions")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Mast-cell burden")
        st.write(
            "How many mast cells are present, and how much clonal mast-cell "
            "disease is represented by the available measurement?"
        )
        st.write("Examples to investigate: bone-marrow mast-cell percentage, KIT D816V variant allele fraction.")

    with col2:
        st.markdown("### Mast-cell activation")
        st.write(
            "What evidence is there that mast cells are actively releasing "
            "mediators or changing their functional state?"
        )
        st.write("Examples to investigate: acute-versus-baseline tryptase and urinary mediator measurements.")

    st.warning(
        "These measurements are not interchangeable. A high value in one "
        "measurement does not automatically establish the other biological process."
    )

with tab2:
    st.subheader("Dataset register")
    st.write(
        "We will add public datasets here after checking their access conditions, "
        "sample types, disease context, assay methods, and available variables."
    )

    starter = pd.DataFrame([
        {
            "accession": "GSE222830",
            "context": "Systemic mastocytosis",
            "data_type": "Single-cell RNA-seq and plasma proteomics",
            "status": "To inspect",
            "limitations": "Very small patient cohort; raw data access is restricted"
        }
    ])
    st.dataframe(starter, use_container_width=True, hide_index=True)

    uploaded = st.file_uploader(
        "Later: upload a dataset metadata or results CSV",
        type=["csv"]
    )
    if uploaded is not None:
        data = pd.read_csv(uploaded)
        st.success(f"Loaded {len(data)} rows and {len(data.columns)} columns.")
        st.dataframe(data.head(20), use_container_width=True)

with tab3:
    st.subheader("Evidence rules")
    st.markdown("""
    - Keep burden and activation measurements separate.
    - Record the dataset accession and source for every imported file.
    - Preserve original units and assay descriptions.
    - Mark missing, restricted, or incompatible data rather than guessing.
    - Treat correlations as associations, not proof of causation.
    - Do not combine different cohorts as if they were one patient-level dataset.
    """)
    st.subheader("Current project status")
    st.write(
        "This is the initial application scaffold. No patient-level dataset has "
        "been imported, and no biological conclusion is being drawn yet."
    )
