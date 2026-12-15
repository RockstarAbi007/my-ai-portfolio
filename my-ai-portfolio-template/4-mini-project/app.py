
import streamlit as st
import pandas as pd
import plotly.express as px
import io
import hashlib
import html

from src.data_processor import (
    load_purchase_orders,
    validate_columns,
    validate_data,
    calculate_supplier_metrics
)

from src.scoring_engine import calculate_supplier_scores

from src.ai_engine import (
    generate_supplier_review,
    generate_improvement_email,
    generate_overall_summary
)


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="NEXUS | Supplier Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. GLASSMORPHISM DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(
            circle at 5% 5%,
            rgba(20, 145, 190, 0.13),
            transparent 30%
        ),
        radial-gradient(
            circle at 95% 90%,
            rgba(110, 70, 190, 0.12),
            transparent 32%
        ),
        #081426;
    color: #EAF4FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0B1B30 0%,
        #101C35 100%
    );
    border-right: 1px solid rgba(54, 221, 245, 0.22);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

/* BRAND */

.brand-title {
    font-size: 30px;
    font-weight: 850;
    color: #36DDF5;
    letter-spacing: 2px;
}

.brand-subtitle {
    font-size: 11px;
    color: #AFC2D8;
    letter-spacing: 1.8px;
    line-height: 1.8;
}

/* NAVIGATION */

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 12px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(20, 43, 65, 0.55);
    border: 1px solid rgba(130, 170, 210, 0.12);
    border-radius: 12px;
    padding: 14px 12px;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(25, 75, 105, 0.65);
    border-color: rgba(54, 221, 245, 0.45);
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(
    input:checked
) {
    background: linear-gradient(
        100deg,
        rgba(8, 126, 170, 0.35),
        rgba(102, 84, 200, 0.25)
    );

    border: 1px solid rgba(54, 221, 245, 0.65);
    box-shadow: 0 0 18px rgba(54, 221, 245, 0.10);
}

/* GENERAL TEXT */

h1, h2, h3 {
    color: #F1F7FF !important;
    font-weight: 700 !important;
}

p {
    color: #B8C9DC;
}

/* HERO HEADER */

.hero-container {
    padding: 25px 28px;
    margin-bottom: 25px;

    background: linear-gradient(
        110deg,
        rgba(19, 52, 78, 0.85),
        rgba(34, 35, 76, 0.72)
    );

    border: 1px solid rgba(54, 221, 245, 0.28);
    border-radius: 18px;

    box-shadow:
        0 10px 35px rgba(0, 0, 0, 0.2),
        inset 0 1px 0 rgba(255, 255, 255, 0.05);
}

.hero-eyebrow {
    color: #36DDF5;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.hero-title {
    color: #F2F8FF;
    font-size: 32px;
    font-weight: 800;
    margin: 0;
}

.hero-description {
    color: #AFC2D8;
    font-size: 14px;
    margin-top: 10px;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(22, 49, 73, 0.88),
        rgba(15, 31, 54, 0.88)
    );

    border: 1px solid rgba(54, 221, 245, 0.2);
    border-radius: 16px;
    padding: 20px;

    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.2);
    backdrop-filter: blur(14px);
    transition: all 0.25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: rgba(54, 221, 245, 0.65);
    box-shadow: 0 0 20px rgba(54, 221, 245, 0.12);
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: #AFC2D8 !important;
}

[data-testid="stMetricValue"] {
    color: #36DDF5 !important;
    font-weight: 800;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        100deg,
        #087EAA,
        #6654C8
    );

    color: #FFFFFF;
    border: 1px solid rgba(54, 221, 245, 0.35);
    border-radius: 10px;
    padding: 0.55rem 1.2rem;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #36DDF5;
    box-shadow: 0 0 18px rgba(54, 221, 245, 0.3);
    transform: translateY(-2px);
}

/* DOWNLOAD BUTTONS */

.stDownloadButton > button {
    background: rgba(25, 65, 90, 0.8);
    color: #36DDF5;
    border: 1px solid rgba(54, 221, 245, 0.4);
    border-radius: 10px;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: rgba(15, 37, 59, 0.65);
    border: 1px dashed rgba(54, 221, 245, 0.5);
    border-radius: 14px;
    padding: 16px;
}

/* SELECT BOXES */

[data-baseweb="select"] > div {
    background-color: #142B40;
    border-color: rgba(54, 221, 245, 0.3);
    border-radius: 10px;
}

/* TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid rgba(54, 221, 245, 0.18);
    border-radius: 12px;
    overflow: hidden;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* DIVIDERS */

hr {
    border-color: rgba(130, 170, 210, 0.18);
}

/* HIDE STREAMLIT BRANDING */

#MainMenu,
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. SESSION STATE
# ==========================================================

session_defaults = {
    "purchase_orders_df": None,
    "supplier_metrics": None,
    "supplier_scores": None,
    "supplier_review": None,
    "review_supplier": None,
    "improvement_email": None,
    "overall_summary": None,
    "dataset_signature": None
}

for key, value in session_defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def clear_ai_reports():

    st.session_state.supplier_review = None
    st.session_state.review_supplier = None
    st.session_state.improvement_email = None
    st.session_state.overall_summary = None


def clear_dataset():

    st.session_state.purchase_orders_df = None
    st.session_state.supplier_metrics = None
    st.session_state.supplier_scores = None
    st.session_state.dataset_signature = None

    clear_ai_reports()


# ==========================================================
# 4. REUSABLE COMPONENTS
# ==========================================================

def render_header(eyebrow, title, description):

    st.html(f"""
        <div class="hero-container">

            <div class="hero-eyebrow">
                {html.escape(str(eyebrow))}
            </div>

            <div class="hero-title">
                {html.escape(str(title))}
            </div>

            <div class="hero-description">
                {html.escape(str(description))}
            </div>

        </div>
    """)


def render_highlight_card(label, supplier, score, color):

    safe_supplier = html.escape(str(supplier))

    st.html(f"""
        <div class="hero-container"
             style="border-color:{color}66;">

            <div style="
                color:{color};
                font-size:12px;
                font-weight:700;
                letter-spacing:1px;
            ">
                {html.escape(str(label))}
            </div>

            <div style="
                font-size:25px;
                font-weight:800;
                color:#F1F7FF;
                margin-top:10px;
            ">
                {safe_supplier}
            </div>

            <div style="
                font-size:30px;
                font-weight:800;
                color:{color};
                margin-top:5px;
            ">
                {score:.2f}
            </div>

            <div style="color:#AFC2D8;font-size:12px;">
                Overall performance score
            </div>

        </div>
    """)


def style_chart(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#DCEBFA",
        margin=dict(l=20, r=20, t=65, b=20),
        legend_title_text=""
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="rgba(130,170,210,0.12)",
        zeroline=False
    )

    return fig


def render_csv_preview(df):

    st.markdown("### Purchase Order Data Preview")

    st.caption(
        f"Showing the first 10 records from "
        f"{len(df)} uploaded purchase orders."
    )

    preview_df = df.head(10).copy()

    date_columns = [
        "order_date",
        "expected_date",
        "received_date"
    ]

    for column in date_columns:

        if column in preview_df.columns:

            preview_df[column] = pd.to_datetime(
                preview_df[column],
                errors="coerce"
            ).dt.strftime("%Y-%m-%d")

    st.dataframe(
        preview_df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================================
# 5. SIDEBAR BRANDING AND NAVIGATION
# ==========================================================

with st.sidebar:

    st.html("""
        <div style="padding:12px 4px 24px 4px;">

            <div class="brand-title">
                ◈ NEXUS
            </div>

            <div class="brand-subtitle">
                AI-POWERED<br>
                PROCUREMENT ANALYTICS
            </div>

        </div>
    """)

    st.divider()

    page = st.radio(
        "Pages",
        [
            "📊  Supplier Analysis",
            "🤖  AI Supplier Reviews",
            "📑  AI Reports"
        ],
        label_visibility="collapsed"
    )


# ==========================================================
# 6. SUPPLIER ANALYSIS PAGE
# ==========================================================

if page == "📊  Supplier Analysis":

    render_header(
        "PROCUREMENT INTELLIGENCE",
        "Supplier Analysis",
        "Analyse supplier performance, identify risks and evaluate procurement efficiency."
    )

    # ------------------------------------------------------
    # DATASET UPLOAD
    # ------------------------------------------------------

    st.markdown("### Purchase Order Dataset")

    st.write(
        "Upload your purchase-order CSV file to begin supplier performance analysis."
    )

    uploaded_file = st.file_uploader(
        "Upload purchase_orders.csv",
        type=["csv"],
        key="purchase_orders_upload"
    )

    if uploaded_file is not None:

        try:

            file_bytes = uploaded_file.getvalue()

            signature = hashlib.sha256(
                file_bytes
            ).hexdigest()

            if signature != st.session_state.dataset_signature:

                with st.spinner(
                    "Validating and processing dataset..."
                ):

                    df = load_purchase_orders(
                        io.BytesIO(file_bytes)
                    )

                    validate_columns(df)
                    validate_data(df)

                    metrics_df = calculate_supplier_metrics(df)

                    scores_df = calculate_supplier_scores(
                        metrics_df
                    )

                    # Save only after all processing succeeds.
                    st.session_state.purchase_orders_df = df.copy()

                    st.session_state.supplier_metrics = (
                        metrics_df.copy()
                    )

                    st.session_state.supplier_scores = (
                        scores_df.copy()
                    )

                    st.session_state.dataset_signature = signature

                    clear_ai_reports()

                st.success(
                    "Dataset validated and processed successfully."
                )

        except Exception as e:

            clear_dataset()

            st.error(
                f"Dataset validation failed: {e}"
            )

    # ------------------------------------------------------
    # RETRIEVE STORED DATA
    # ------------------------------------------------------

    df = st.session_state.purchase_orders_df

    metrics_df = st.session_state.supplier_metrics

    scores_df = st.session_state.supplier_scores

    # ------------------------------------------------------
    # DISPLAY ANALYSIS
    # ------------------------------------------------------

    if df is None:

        st.info(
            "Your supplier analytics will appear here after uploading "
            "a valid purchase-order dataset."
        )

    else:

        st.divider()

        # --------------------------------------------------
        # DATASET INFORMATION
        # --------------------------------------------------

        st.markdown("### Dataset Information")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Purchase Orders",
            f"{len(df):,}"
        )

        col2.metric(
            "Suppliers",
            df["supplier"].nunique()
        )

        col3.metric(
            "Average Supplier Score",
            f"{scores_df['overall_score'].mean():.2f}/100"
        )

        # --------------------------------------------------
        # CSV PREVIEW
        # --------------------------------------------------

        st.divider()

        render_csv_preview(df)

        st.caption(
            "Date columns are displayed in YYYY-MM-DD format. "
            "The original dataset remains unchanged."
        )

        # --------------------------------------------------
        # DELIVERY CALCULATION EXPLANATION
        # --------------------------------------------------

        st.divider()

        with st.expander("How delivery performance is calculated"):

            st.write(
                """
                - **On-time:** Received on or before the expected date.
                - **Late:** Received after the expected date.
                - **Overdue:** Not received and expected date has passed.
                - **Pending:** Not received, but the expected date has not passed.
                """
            )

            st.write(
                """
                Delivery rate is calculated as:

                On-time received orders / (All received orders + Overdue orders) × 100.

                Future-due pending orders are excluded from the delivery-rate
                denominator because their delivery deadline has not passed.
                """
            )

            st.write(
                """
                Quality rejection rate is calculated using received orders.
                Average unit price uses all purchase orders.
                """
            )

        # --------------------------------------------------
        # SUPPLIER HIGHLIGHTS
        # --------------------------------------------------

        st.divider()

        st.markdown("### Supplier Highlights")

        best_supplier = scores_df.iloc[0]

        lowest_supplier = scores_df.iloc[-1]

        col1, col2 = st.columns(2)

        with col1:

            render_highlight_card(
                "TOP PERFORMING SUPPLIER",
                best_supplier["supplier"],
                best_supplier["overall_score"],
                "#34D399"
            )

        with col2:

            render_highlight_card(
                "NEEDS IMPROVEMENT",
                lowest_supplier["supplier"],
                lowest_supplier["overall_score"],
                "#FBBF24"
            )

        # --------------------------------------------------
        # SUPPLIER PERFORMANCE ANALYSIS
        # --------------------------------------------------

        st.divider()

        st.markdown("### Supplier Performance Analysis")

        score_chart = px.bar(
            scores_df,
            x="supplier",
            y="overall_score",
            text="overall_score",
            color="overall_score",
            color_continuous_scale=[
                "#087EAA",
                "#36DDF5",
                "#8B72E8"
            ],
            title="Overall Supplier Performance"
        )

        score_chart.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside"
        )

        score_chart.update_layout(
            yaxis_range=[0, 110],
            coloraxis_showscale=False
        )

        score_chart = style_chart(score_chart)

        st.plotly_chart(
            score_chart,
            use_container_width=True
        )

        # --------------------------------------------------
        # SUPPLIER PERFORMANCE METRICS
        # --------------------------------------------------

        st.markdown("### Supplier Performance Metrics")

        st.dataframe(
            metrics_df.round(2),
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------------------------
        # SUPPLIER LEADERBOARD
        # --------------------------------------------------

        st.divider()

        st.markdown("### 🏆 Supplier Leaderboard")

        st.caption(
            "Rankings are calculated using the coded weighted scoring model."
        )

        leaderboard_columns = [
            "rank",
            "supplier",
            "delivery_score",
            "quality_score",
            "cost_score",
            "overall_score"
        ]

        st.dataframe(
            scores_df[leaderboard_columns].round(2),
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------------------------
        # DELIVERY VS QUALITY
        # --------------------------------------------------

        st.divider()

        st.markdown("### Delivery vs Quality Performance")

        comparison_df = scores_df[
            [
                "supplier",
                "delivery_score",
                "quality_score"
            ]
        ].melt(
            id_vars="supplier",
            var_name="Performance Factor",
            value_name="Score"
        )

        comparison_df["Performance Factor"] = (
            comparison_df["Performance Factor"].map({
                "delivery_score": "Delivery",
                "quality_score": "Quality"
            })
        )

        comparison_chart = px.bar(
            comparison_df,
            x="supplier",
            y="Score",
            color="Performance Factor",
            barmode="group",
            color_discrete_map={
                "Delivery": "#36DDF5",
                "Quality": "#A78BFA"
            },
            title="Delivery and Quality Comparison"
        )

        comparison_chart.update_layout(
            yaxis_range=[0, 110]
        )

        comparison_chart = style_chart(
            comparison_chart
        )

        st.plotly_chart(
            comparison_chart,
            use_container_width=True
        )

        # --------------------------------------------------
        # COST PERFORMANCE
        # --------------------------------------------------

        st.divider()

        st.markdown("### Cost Performance Analysis")

        cost_chart = px.bar(
            scores_df,
            x="supplier",
            y="average_price",
            color="supplier",
            title="Average Unit Price by Supplier"
        )

        cost_chart.update_layout(
            showlegend=False
        )

        cost_chart = style_chart(cost_chart)

        st.plotly_chart(
            cost_chart,
            use_container_width=True
        )

        # --------------------------------------------------
        # SCORING MODEL
        # --------------------------------------------------

        st.divider()

        st.markdown("### Weighted Supplier Scoring Model")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Delivery Weight",
            "40%"
        )

        col2.metric(
            "Quality Weight",
            "35%"
        )

        col3.metric(
            "Cost Weight",
            "25%"
        )

        st.html("""
            <div class="hero-container">

                <div style="
                    color:#36DDF5;
                    font-weight:700;
                    letter-spacing:1px;
                ">
                    OVERALL SCORING FORMULA
                </div>

                <div style="
                    color:#F1F7FF;
                    font-size:18px;
                    font-weight:700;
                    margin-top:12px;
                ">
                    Overall Score =
                    (Delivery × 0.40) +
                    (Quality × 0.35) +
                    (Cost × 0.25)
                </div>

            </div>
        """)

        st.caption(
            "Cost score is relative to the lowest average unit price "
            "in the uploaded supplier dataset."
        )


# ==========================================================
# 7. AI SUPPLIER REVIEWS PAGE
# ==========================================================

elif page == "🤖  AI Supplier Reviews":

    render_header(
        "ARTIFICIAL INTELLIGENCE",
        "AI Supplier Reviews",
        "Generate individual supplier performance reviews using the Groq AI model."
    )

    scores_df = st.session_state.supplier_scores

    if scores_df is None:

        st.info(
            "Please visit Supplier Analysis and upload a valid dataset first."
        )

    else:

        st.markdown("### Select Supplier")

        selected_supplier = st.selectbox(
            "Choose a supplier",
            scores_df["supplier"].tolist()
        )

        selected_data = scores_df[
            scores_df["supplier"] == selected_supplier
        ].iloc[0]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Overall Score",
            f"{selected_data['overall_score']:.2f}/100"
        )

        col2.metric(
            "Delivery Rate",
            f"{selected_data['on_time_rate']:.2f}%"
        )

        col3.metric(
            "Rejection Rate",
            f"{selected_data['rejection_rate']:.2f}%"
        )

        st.divider()

        if st.button(
            "✨ Generate AI Performance Review",
            type="primary"
        ):

            try:

                with st.spinner(
                    "AI is analysing supplier performance..."
                ):

                    review = generate_supplier_review(
                        selected_data.to_dict()
                    )

                st.session_state.supplier_review = review

                st.session_state.review_supplier = (
                    selected_supplier
                )

            except Exception as e:

                st.session_state.supplier_review = None

                st.error(
                    f"AI review failed: {e}"
                )

        if st.session_state.supplier_review:

            st.divider()

            st.markdown("### Generated Quarterly Review")

            safe_supplier = html.escape(
                str(st.session_state.review_supplier)
            )

            st.html(f"""
                <div class="hero-container">

                    <div class="hero-eyebrow">
                        AI-GENERATED SUPPLIER REVIEW
                    </div>

                    <div class="hero-title">
                        {safe_supplier}
                    </div>

                </div>
            """)

            st.markdown(
                st.session_state.supplier_review
            )

            st.download_button(
                "⬇ Download Supplier Review",
                data=st.session_state.supplier_review,
                file_name="supplier_review.txt",
                mime="text/plain",
                key="download_review"
            )

            st.caption(
                "AI-generated content. Review the figures and recommendations "
                "before using this report externally."
            )


# ==========================================================
# 8. AI REPORTS PAGE
# ==========================================================

elif page == "📑  AI Reports":

    render_header(
        "ARTIFICIAL INTELLIGENCE",
        "AI Reports Center",
        "Generate supplier improvement emails and management summaries."
    )

    scores_df = st.session_state.supplier_scores

    if scores_df is None:

        st.info(
            "Please visit Supplier Analysis and upload a valid dataset first."
        )

    else:

        # --------------------------------------------------
        # IMPROVEMENT EMAIL
        # --------------------------------------------------

        st.markdown("### 📧 Supplier Improvement Email")

        lowest_supplier = scores_df.iloc[-1]

        col1, col2 = st.columns(2)

        col1.metric(
            "Lowest-Ranked Supplier",
            lowest_supplier["supplier"]
        )

        col2.metric(
            "Overall Performance Score",
            f"{lowest_supplier['overall_score']:.2f}/100"
        )

        if st.button(
            "✨ Generate Improvement Email",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Generating supplier improvement email..."
                ):

                    email_content = generate_improvement_email(
                        lowest_supplier.to_dict()
                    )

                st.session_state.improvement_email = (
                    email_content
                )

            except Exception as e:

                st.session_state.improvement_email = None

                st.error(
                    f"Email generation failed: {e}"
                )

        if st.session_state.improvement_email:

            st.markdown("#### Generated Improvement Email")

            st.markdown(
                st.session_state.improvement_email
            )

            st.download_button(
                "⬇ Download Improvement Email",
                data=st.session_state.improvement_email,
                file_name="supplier_improvement_email.txt",
                mime="text/plain",
                key="download_email"
            )

            st.caption(
                "AI-generated draft. Review before sending it to a supplier."
            )

        # --------------------------------------------------
        # OVERALL SUPPLIER SUMMARY
        # --------------------------------------------------

        st.divider()

        st.markdown("### 📊 Overall Supplier Base Summary")

        if st.button(
            "✨ Generate Overall Supplier Summary",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Generating management summary..."
                ):

                    summary = generate_overall_summary(
                        scores_df
                    )

                st.session_state.overall_summary = summary

            except Exception as e:

                st.session_state.overall_summary = None

                st.error(
                    f"Summary generation failed: {e}"
                )

        if st.session_state.overall_summary:

            st.markdown("#### Management Summary")

            st.markdown(
                st.session_state.overall_summary
            )

            st.download_button(
                "⬇ Download Overall Summary",
                data=st.session_state.overall_summary,
                file_name="overall_supplier_summary.txt",
                mime="text/plain",
                key="download_summary"
            )

            st.caption(
                "AI-generated management summary. Verify its contents "
                "before making procurement decisions."
            )
