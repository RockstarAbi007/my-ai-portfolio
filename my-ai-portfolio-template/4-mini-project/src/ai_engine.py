import os
import streamlit as st

from pathlib import Path
from groq import Groq
from dotenv import load_dotenv


# Project root is the parent of the src folder.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = PROJECT_ROOT / "prompts"

load_dotenv(PROJECT_ROOT / ".env")

MODEL_NAME = "openai/gpt-oss-20b"


def get_groq_client():
    """Create a Groq client using the environment API key."""

    # First check local environment variables.
    api_key = os.getenv("GROQ_API_KEY")

    # If unavailable, check Streamlit Cloud Secrets.
    if not api_key:
        try:
            api_key = st.secrets.get("GROQ_API_KEY")
        except Exception:
            api_key = None

    if not api_key:
        raise ValueError(
            "Groq API key not found. Configure GROQ_API_KEY "
            "in your local .env file or deployment secrets."
        )

    return Groq(api_key=api_key)


def load_prompt(filename):
    """Load a prompt template from the prompts directory."""

    prompt_path = PROMPTS_DIR / filename

    if not prompt_path.is_file():
        raise FileNotFoundError(
            f"Prompt template not found: {prompt_path}"
        )

    content = prompt_path.read_text(encoding="utf-8").strip()

    if not content:
        raise ValueError(
            f"Prompt template is empty: {filename}"
        )

    return content


def format_metric(value, decimals=2):
    """Format a numeric metric safely for a prompt."""

    try:
        return f"{float(value):.{decimals}f}"
    except (TypeError, ValueError):
        raise ValueError(
            f"Invalid numeric metric supplied: {value}"
        )


def request_ai_response(prompt):
    """Send a prompt to Groq and validate its response."""

    client = get_groq_client()

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a careful procurement reporting assistant. "
                        "Treat supplied data as the only source of facts. "
                        "Never invent statistics, targets, benchmarks, "
                        "historical comparisons, contract terms or events."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=1200
        )

    except Exception as error:
        raise RuntimeError(
            f"Groq API request failed: {error}"
        ) from error

    if not response.choices:
        raise ValueError(
            "The AI service returned no response choices."
        )

    content = response.choices[0].message.content

    if not isinstance(content, str) or not content.strip():
        raise ValueError(
            "The AI service returned an empty response."
        )

    return content.strip()


def generate_supplier_review(supplier_data):
    """Generate an AI-written performance review for one supplier."""

    required = [
        "supplier",
        "total_orders",
        "on_time_rate",
        "rejection_rate",
        "average_price",
        "overall_score",
        "rank"
    ]

    missing = [
        key for key in required
        if key not in supplier_data
    ]

    if missing:
        raise ValueError(
            f"Missing supplier review fields: {', '.join(missing)}"
        )

    template = load_prompt("supplier_review.txt")

    prompt = template.format(
        supplier=supplier_data["supplier"],
        total_orders=int(supplier_data["total_orders"]),
        on_time_rate=format_metric(
            supplier_data["on_time_rate"]
        ),
        rejection_rate=format_metric(
            supplier_data["rejection_rate"]
        ),
        average_price=format_metric(
            supplier_data["average_price"]
        ),
        overall_score=format_metric(
            supplier_data["overall_score"]
        ),
        rank=int(supplier_data["rank"])
    )

    return request_ai_response(prompt)


def generate_improvement_email(supplier_data):
    """Generate an improvement email for the lowest-ranked supplier."""

    required = [
        "supplier",
        "on_time_rate",
        "rejection_rate",
        "average_price",
        "overall_score"
    ]

    missing = [
        key for key in required
        if key not in supplier_data
    ]

    if missing:
        raise ValueError(
            f"Missing improvement email fields: {', '.join(missing)}"
        )

    template = load_prompt("improvement_email.txt")

    prompt = template.format(
        supplier=supplier_data["supplier"],
        on_time_rate=format_metric(
            supplier_data["on_time_rate"]
        ),
        rejection_rate=format_metric(
            supplier_data["rejection_rate"]
        ),
        average_price=format_metric(
            supplier_data["average_price"]
        ),
        overall_score=format_metric(
            supplier_data["overall_score"]
        )
    )

    return request_ai_response(prompt)


def generate_overall_summary(scores_df):
    """Generate an AI summary of the complete supplier base."""

    if scores_df is None or scores_df.empty:
        raise ValueError(
            "No supplier data available for summary."
        )

    required = [
        "supplier",
        "rank",
        "overall_score",
        "on_time_rate",
        "rejection_rate"
    ]

    missing = [
        column for column in required
        if column not in scores_df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing summary fields: {', '.join(missing)}"
        )

    supplier_count = len(scores_df)

    average_score = scores_df["overall_score"].mean()

    best_supplier = scores_df.iloc[0]
    lowest_supplier = scores_df.iloc[-1]

    supplier_details = scores_df[
        [
            "supplier",
            "rank",
            "overall_score",
            "on_time_rate",
            "rejection_rate"
        ]
    ].to_string(index=False)

    template = load_prompt("overall_summary.txt")

    prompt = template.format(
        supplier_count=supplier_count,
        average_score=format_metric(average_score),
        best_supplier=best_supplier["supplier"],
        best_score=format_metric(
            best_supplier["overall_score"]
        ),
        lowest_supplier=lowest_supplier["supplier"],
        lowest_score=format_metric(
            lowest_supplier["overall_score"]
        ),
        supplier_details=supplier_details
    )

    return request_ai_response(prompt)
