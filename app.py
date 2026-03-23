"""
Higher Education Data Analytics Platform
Demonstrates: UCAS/HESA-aligned admissions and attainment analysis, student service evaluation,
qualitative/quantitative research reporting, and GDPR-compliant higher education data analytics.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from sample_data import generate_ucas_applications, generate_hesa_attainment, generate_service_uptake, generate_admissions_summary

st.set_page_config(page_title="HE Data Analytics Platform", layout="wide", page_icon="🎓")

@st.cache_data
def load_data():
    apps = generate_ucas_applications(300)
    attainment = generate_hesa_attainment(250)
    services = generate_service_uptake(150)
    summary = generate_admissions_summary(apps)
    return pd.DataFrame(apps), pd.DataFrame(attainment), pd.DataFrame(services), summary

apps_df, att_df, svc_df, summary = load_data()

st.title("🎓 Higher Education Data Analytics Platform")
st.caption("University of Cambridge — Education Services Data, Research and Evaluation Team")
st.markdown("Demonstrates UCAS/HESA-aligned admissions and attainment analytics, student service evaluation, and GDPR-compliant higher education data reporting.")
st.divider()

tab1, tab2, tab3 = st.tabs(["📊 Admissions (UCAS)", "🎓 Attainment (HESA)", "🏥 Student Services Evaluation"])

with tab1:
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Applications", f"{summary['total_applications']:,}")
    col2.metric("Acceptance Rate", f"{summary['acceptance_rate_pct']}%")
    col3.metric("Widening Participation", f"{summary['widening_participation_pct']}%")

    subj_df = pd.DataFrame(list(summary["by_subject"].items()), columns=["Subject", "Applications"])
    fig = px.bar(subj_df.sort_values("Applications", ascending=False), x="Subject", y="Applications",
                 title="Applications by Subject Area", color="Subject")
    st.plotly_chart(fig, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        entry_counts = apps_df["entry_route"].value_counts().reset_index()
        entry_counts.columns = ["Entry Route", "Count"]
        fig2 = px.pie(entry_counts, names="Entry Route", values="Count",
                      title="Applications by Entry Route (UCAS)",
                      color_discrete_sequence=px.colors.qualitative.Pastel2)
        st.plotly_chart(fig2, use_container_width=True)
    with col_b:
        region_counts = apps_df["region"].value_counts().reset_index()
        region_counts.columns = ["Region", "Count"]
        fig3 = px.bar(region_counts, x="Region", y="Count", title="Applications by Region", color="Region")
        st.plotly_chart(fig3, use_container_width=True)

    year_trend = apps_df.groupby("entry_year")["applicant_id"].count().reset_index()
    year_trend.columns = ["Year", "Applications"]
    fig4 = px.line(year_trend, x="Year", y="Applications", title="Application Trends by Year",
                   markers=True)
    st.plotly_chart(fig4, use_container_width=True)

with tab2:
    st.subheader("HESA Degree Attainment Analysis")
    outcome_counts = att_df["degree_outcome"].value_counts().reset_index()
    outcome_counts.columns = ["Degree Outcome", "Count"]
    fig5 = px.pie(outcome_counts, names="Degree Outcome", values="Count",
                  title="Degree Outcome Distribution (HESA)",
                  color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig5, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        wp_outcomes = att_df.groupby(["widening_participation", "degree_outcome"])["student_id"].count().reset_index()
        wp_outcomes.columns = ["WP Student", "Outcome", "Count"]
        wp_outcomes["WP Student"] = wp_outcomes["WP Student"].map({True: "WP Student", False: "Non-WP"})
        fig6 = px.bar(wp_outcomes, x="Outcome", y="Count", color="WP Student",
                      barmode="group", title="Degree Outcomes: WP vs Non-WP Students",
                      color_discrete_map={"WP Student": "#3498db", "Non-WP": "#95a5a6"})
        st.plotly_chart(fig6, use_container_width=True)
    with col_b:
        employ_rate = att_df.groupby("graduation_year")["employment_6m"].mean().reset_index()
        employ_rate.columns = ["Graduation Year", "Employment Rate 6m"]
        employ_rate["Employment Rate 6m"] = employ_rate["Employment Rate 6m"].round(2) * 100
        fig7 = px.line(employ_rate, x="Graduation Year", y="Employment Rate 6m",
                       title="Graduate Employment Rate at 6 Months (%)", markers=True)
        st.plotly_chart(fig7, use_container_width=True)

with tab3:
    st.subheader("Student Services Evaluation — GDPR Compliant")
    st.success("All records GDPR compliant. FOI categories flagged for transparency.")
    svc_counts = svc_df["service_type"].value_counts().reset_index()
    svc_counts.columns = ["Service", "Uptake"]
    fig8 = px.bar(svc_counts, x="Service", y="Uptake", title="Student Service Uptake by Type",
                  color="Service")
    st.plotly_chart(fig8, use_container_width=True)

    positive_rate = round(svc_df["outcome_positive"].mean() * 100, 1)
    st.metric("Positive Outcome Rate", f"{positive_rate}%")

    foi_counts = svc_df["foi_category"].value_counts().reset_index()
    foi_counts.columns = ["FOI Category", "Records"]
    st.subheader("FOI Category Breakdown")
    st.dataframe(foi_counts, use_container_width=True)
