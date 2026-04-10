import textwrap
from datetime import date

import streamlit as st

st.set_page_config(page_title="Online Patent Drafting Tool", layout="wide")

st.title("🧠 Online Patent Drafting Tool")
st.caption("Draft invention disclosures, claims, and filing-ready sections in one place.")

with st.sidebar:
    st.header("Document Options")
    patent_type = st.selectbox(
        "Patent type",
        ["Utility", "Provisional", "Design", "PCT Application"],
    )
    jurisdiction = st.selectbox(
        "Jurisdiction",
        ["United States (USPTO)", "WIPO (PCT)", "European Patent Office", "India", "Other"],
    )
    include_examples = st.checkbox("Include working examples", value=True)
    include_drawings = st.checkbox("Include drawing notes", value=True)
    filing_date = st.date_input("Target filing date", value=date.today())

st.markdown("---")

col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("1) Invention Intake")
    title = st.text_input("Invention title", placeholder="e.g., Adaptive Thermal Battery Control System")
    technical_field = st.text_area(
        "Technical field",
        placeholder="Describe the technology area and class of invention.",
        height=90,
    )
    problem_statement = st.text_area(
        "Problem solved",
        placeholder="What technical problem does this invention solve?",
        height=110,
    )
    core_solution = st.text_area(
        "Core solution",
        placeholder="Explain the key architecture, process, or method.",
        height=130,
    )
    key_components = st.text_area(
        "Key components / modules",
        placeholder="List hardware, software, data flows, sensors, actuators, etc.",
        height=110,
    )

with col_right:
    st.subheader("2) Claim Strategy")
    independent_claims = st.number_input("Independent claims", min_value=1, max_value=10, value=2)
    dependent_claims = st.number_input("Dependent claims", min_value=0, max_value=40, value=8)
    novelty_points = st.text_area(
        "Novelty points",
        placeholder="Bulleted list of novel features over known prior art.",
        height=140,
    )
    use_case = st.text_area(
        "Primary use case",
        placeholder="Describe the first commercial or operational use case.",
        height=90,
    )


def build_patent_draft() -> str:
    clean_title = title.strip() or "Untitled Invention"

    background = textwrap.fill(
        (
            problem_statement.strip()
            or "Conventional systems exhibit limitations in efficiency, reliability, and adaptability."
        ),
        width=100,
    )

    summary = textwrap.fill(
        (
            core_solution.strip()
            or "The disclosed embodiments provide a technical architecture that improves operational performance."
        ),
        width=100,
    )

    components = [c.strip() for c in key_components.split("\n") if c.strip()]
    novelty = [n.strip() for n in novelty_points.split("\n") if n.strip()]

    if not components:
        components = [
            "A processing module configured to execute control logic",
            "An input interface to receive sensor or user data",
            "An output interface to deliver commands or recommendations",
        ]

    if not novelty:
        novelty = [
            "Adaptive control of operating parameters based on dynamic context",
            "Reduced energy consumption and improved response time",
            "Modular architecture allowing configurable deployment",
        ]

    claims_section = []
    claims_section.append("1. An apparatus comprising:")
    for idx, component in enumerate(components, start=1):
        suffix = ";" if idx < len(components) else "."
        claims_section.append(f"   {idx}) {component}{suffix}")

    for dep in range(2, int(independent_claims + dependent_claims) + 1):
        claims_section.append(
            f"{dep}. The apparatus of claim 1, wherein the system is configured to "
            f"perform feature set {dep - 1} under predefined operating conditions."
        )

    examples_block = ""
    if include_examples:
        examples_block = (
            "\nDETAILED EXAMPLE\n"
            "Example 1 describes an embodiment where the system receives live input signals, "
            "computes an optimized state estimate, and issues control actions in less than 200 ms."
        )

    drawings_block = ""
    if include_drawings:
        drawings_block = (
            "\nBRIEF DESCRIPTION OF DRAWINGS\n"
            "FIG. 1 illustrates a high-level system architecture.\n"
            "FIG. 2 illustrates a process flow for runtime optimization.\n"
            "FIG. 3 illustrates an interface for parameter configuration and monitoring."
        )

    novelty_bullets = "\n".join([f"- {item}" for item in novelty])
    component_bullets = "\n".join([f"- {item}" for item in components])

    draft = f"""
PATENT DRAFT (AUTO-GENERATED)
========================================

Title: {clean_title}
Type: {patent_type}
Jurisdiction: {jurisdiction}
Target Filing Date: {filing_date}

TECHNICAL FIELD
{technical_field.strip() or 'The disclosure relates generally to computer-implemented and electromechanical systems.'}

BACKGROUND
{background}

SUMMARY
{summary}

KEY COMPONENTS
{component_bullets}

NOVELTY HIGHLIGHTS
{novelty_bullets}

PRIMARY USE CASE
{use_case.strip() or 'Industrial and enterprise-scale deployment scenarios requiring adaptive control.'}

CLAIMS
"""

    draft += "\n".join(claims_section)
    draft += examples_block
    draft += drawings_block
    draft += "\n\n--- End of Draft ---\n"

    return draft.strip() + "\n"


st.subheader("3) Generate Draft")
col_a, col_b = st.columns(2)

with col_a:
    generate = st.button("Generate Patent Draft", type="primary", use_container_width=True)
with col_b:
    clear = st.button("Clear Form", use_container_width=True)

if clear:
    st.experimental_rerun()

if generate:
    draft_text = build_patent_draft()
    st.success("Draft generated successfully.")
    st.text_area("Generated draft", value=draft_text, height=500)

    st.download_button(
        label="Download as .txt",
        data=draft_text.encode("utf-8"),
        file_name="patent_draft.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.download_button(
        label="Download as .md",
        data=draft_text.encode("utf-8"),
        file_name="patent_draft.md",
        mime="text/markdown",
        use_container_width=True,
    )

st.markdown("---")
st.info(
    "This tool is for drafting assistance only and does not constitute legal advice. "
    "Have a registered patent attorney/agent review before filing."
)
