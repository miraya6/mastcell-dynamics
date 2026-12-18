import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="MastCell Dynamics", page_icon="🧬", layout="wide")

st.title("MastCell Dynamics")
st.caption("Exploratory computational research workspace | Systemic mastocytosis")

st.warning(
    "Research prototype only. Not a diagnostic, prognostic, or treatment tool. "
    "Do not upload identifiable patient information."
)

st.header("Research question")
st.write(
    "Can integrated biological measurements help distinguish mast-cell burden "
    "from mast-cell activation while preserving biological meaning and making "
    "uncertainty visible?"
)

GEO_URL = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE222830"
SAMPLE_URL = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6932838"

samples = pd.DataFrame([
    {
        "sample_accession": "GSM6932838",
        "study_patient_code": "036",
        "dataset": "GSE222830",
        "organism": "Homo sapiens",
        "specimen_context": "Bone marrow",
        "assay": "Single-cell RNA sequencing",
        "data_status": "Processed sample file listed",
    },
    {
        "sample_accession": "GSM6932839",
        "study_patient_code": "073",
        "dataset": "GSE222830",
        "organism": "Homo sapiens",
        "specimen_context": "Bone marrow",
        "assay": "Single-cell RNA sequencing",
        "data_status": "Processed sample file listed",
    },
    {
        "sample_accession": "GSM6932840",
        "study_patient_code": "089",
        "dataset": "GSE222830",
        "organism": "Homo sapiens",
        "specimen_context": "Bone marrow",
        "assay": "Single-cell RNA sequencing",
        "data_status": "Processed sample file listed",
    },
])

manifest_template = pd.DataFrame([
    {
        "dataset_accession": "GSE222830",
        "sample_accession": "GSM6932838",
        "patient_code": "036",
        "specimen": "Bone marrow",
        "assay": "Single-cell RNA-seq",
        "modality": "Transcriptomics",
        "timepoint": "Not specified in starter manifest",
        "feature_or_measurement": "",
        "value": "",
        "unit": "",
        "source_file": "",
        "processing_status": "Not imported",
        "notes": "Verify against the original GEO record and paper before analysis.",
    },
    {
        "dataset_accession": "GSE222830",
        "sample_accession": "GSM6932839",
        "patient_code": "073",
        "specimen": "Bone marrow",
        "assay": "Single-cell RNA-seq",
        "modality": "Transcriptomics",
        "timepoint": "Not specified in starter manifest",
        "feature_or_measurement": "",
        "value": "",
        "unit": "",
        "source_file": "",
        "processing_status": "Not imported",
        "notes": "Verify against the original GEO record and paper before analysis.",
    },
    {
        "dataset_accession": "GSE222830",
        "sample_accession": "GSM6932840",
        "patient_code": "089",
        "specimen": "Bone marrow",
        "assay": "Single-cell RNA-seq",
        "modality": "Transcriptomics",
        "timepoint": "Not specified in starter manifest",
        "feature_or_measurement": "",
        "value": "",
        "unit": "",
        "source_file": "",
        "processing_status": "Not imported",
        "notes": "Verify against the original GEO record and paper before analysis.",
    },
])

required_columns = [
    "dataset_accession", "sample_accession", "specimen", "assay",
    "modality", "feature_or_measurement", "value", "unit", "source_file"
]

tab1, tab2, tab3, tab4 = st.tabs([
    "Research overview",
    "GSE222830 dataset",
    "Metadata ingestion",
    "Evidence & limitations"
])

with tab1:
    st.subheader("Separate biological dimensions")
    left, right = st.columns(2)
    with left:
        st.markdown("### Mast-cell burden")
        st.write("How much mast-cell disease or clonal mast-cell population is represented?")
        st.write("Examples: bone-marrow mast-cell percentage; KIT D816V variant allele fraction.")
    with right:
        st.markdown("### Mast-cell activation")
        st.write("What evidence indicates mediator release or a change in mast-cell functional state?")
        st.write("Examples: acute-versus-baseline tryptase; urinary mediator measurements.")
    st.info(
        "The dimensions can be related, but they are not interchangeable. "
        "The prototype will not collapse them into one unvalidated score."
    )
    st.subheader("Current build status")
    st.write("Dataset registry: initialized")
    st.write("Sample manifest: initialized")
    st.write("Uploaded metadata validation: available")
    st.write("H5AD expression analysis: not yet implemented")

with tab2:
    st.subheader("GSE222830: source record")
    st.write(
        "Study title: A proteomic and transcriptomic screening demonstrate "
        "increased mast cell-derived CCL23 in systemic mastocytosis."
    )
    st.markdown(f"[Open the official NCBI GEO series record]({GEO_URL})")
    st.metric("Samples listed", "3")
    st.dataframe(samples, use_container_width=True, hide_index=True)
    st.markdown("**Processed data**")
    st.write(
        "GEO lists a combined annotated H5AD file (approximately 783.5 MB) "
        "and processed sample-level H5 files. The combined object is described "
        "as merged and batch-corrected using Harmony."
    )
    st.markdown("**Access note**")
    st.error(
        "The GEO record says raw sequencing data are not provided because of "
        "Swedish legal and GDPR restrictions. This app will not attempt to "
        "retrieve restricted raw data."
    )
    st.caption("Sample record example: " + SAMPLE_URL)

with tab3:
    st.subheader("Metadata ingestion")
    st.write(
        "Start by importing a CSV metadata table. This stage checks structure "
        "and provenance. It does not yet interpret gene expression or calculate "
        "clinical biomarkers."
    )
    st.download_button(
        "Download starter manifest CSV",
        data=manifest_template.to_csv(index=False).encode("utf-8"),
        file_name="GSE222830_metadata_manifest.csv",
        mime="text/csv",
    )
    uploaded = st.file_uploader(
        "Upload a metadata CSV",
        type=["csv"],
        help="Use the starter manifest as a template. Do not upload identifiable patient data.",
    )
    if uploaded is not None:
        try:
            incoming = pd.read_csv(uploaded)
            st.write(f"Rows: {len(incoming)} | Columns: {len(incoming.columns)}")
            missing = [c for c in required_columns if c not in incoming.columns]
            if missing:
                st.error("Missing required columns: " + ", ".join(missing))
            else:
                st.success("Required metadata columns are present.")
                if incoming["sample_accession"].isna().any():
                    st.error("Some rows have no sample accession.")
                elif not incoming["sample_accession"].astype(str).str.startswith("GSM").all():
                    st.warning("Some sample accessions do not look like GEO GSM accessions.")
                else:
                    st.success("Sample accession format check passed.")
                if incoming["dataset_accession"].isna().any():
                    st.error("Some rows have no dataset accession.")
                elif not incoming["dataset_accession"].astype(str).str.startswith("GSE").all():
                    st.warning("Some dataset accessions do not look like GEO GSE accessions.")
                st.dataframe(incoming.head(100), use_container_width=True, hide_index=True)
                st.caption(
                    "Validation here is structural only. It does not confirm that "
                    "measurements, units, or biological annotations are correct."
                )
        except Exception as exc:
            st.error(f"Could not read this CSV: {exc}")

with tab4:
    st.subheader("Evidence and limitations")
    st.markdown("""
    - GSE222830 contains three systemic mastocytosis patient samples.
    - The processed combined object is annotated and batch-corrected; retain that processing history.
    - Raw sequencing data are not openly distributed according to the GEO record.
    - Three patients are not enough to support broad population-level conclusions.
    - Single-cell transcript abundance is not the same as protein activity or mediator release.
    - Missing metadata must remain missing. Do not infer unreported timepoints or units.
    - Correlation does not establish causation.
    """)
    st.subheader("Next technical milestone")
    st.write(
        "Inspect the processed H5AD object and its observation/variable metadata, "
        "then build a read-only expression-data viewer with provenance. Only after "
        "that should we add gene-level summaries or comparisons."
    )
