from agency_swarm.tools import BaseTool
from pydantic import Field
from typing import Optional, List, Dict
import os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()


class LoadCuratedCSV(BaseTool):
    """
    Load the curated Oakland businesses CSV, normalize columns, and filter to Oakland.
    Returns a list of entity dicts with a consistent schema.
    """

    csv_path: Optional[str] = Field(
        default=None,
        description="Path to the curated CSV. If None, uses CSV_PRIMARY_PATH from environment.",
    )
    required_columns: List[str] = Field(
        default_factory=lambda: [
            "name",
            "address",
            "city",
            "state",
            "postal_code",
            "latitude",
            "longitude",
            "category",
            "phone",
            "website",
            "hours",
        ],
        description="Expected columns; missing ones will be added as empty if absent.",
    )

    def run(self) -> List[Dict]:
        # Step 1: Resolve path
        resolved_path = self.csv_path or os.getenv("CSV_PRIMARY_PATH")
        if not resolved_path:
            raise ValueError("CSV path not provided and CSV_PRIMARY_PATH not set in environment")
        if not os.path.exists(resolved_path):
            raise FileNotFoundError(f"CSV file not found: {resolved_path}")

        # Step 2: Load CSV
        df = pd.read_csv(resolved_path)

        # Step 3: Ensure required columns exist
        for col in self.required_columns:
            if col not in df.columns:
                df[col] = None

        # Step 4: Filter to Oakland city if city column exists
        if "city" in df.columns:
            df = df[df["city"].astype(str).str.strip().str.lower() == "oakland"]

        # Step 5: Normalize and coerce types
        def safe_float(x):
            try:
                return float(x)
            except Exception:
                return None

        df["latitude"] = df["latitude"].apply(safe_float)
        df["longitude"] = df["longitude"].apply(safe_float)

        # Step 6: Map to schema
        entities = []
        for _, row in df.iterrows():
            entity = {
                "name": str(row.get("name", "")).strip() or None,
                "address": str(row.get("address", "")).strip() or None,
                "city": str(row.get("city", "")).strip() or None,
                "state": str(row.get("state", "")).strip() or None,
                "postal_code": str(row.get("postal_code", "")).strip() or None,
                "latitude": row.get("latitude"),
                "longitude": row.get("longitude"),
                "category": str(row.get("category", "")).strip() or None,
                "phone": str(row.get("phone", "")).strip() or None,
                "website": str(row.get("website", "")).strip() or None,
                "hours": str(row.get("hours", "")).strip() or None,
                "source": "curated_csv",
                "provenance": {"file": os.path.abspath(resolved_path)},
            }
            entities.append(entity)

        return entities


if __name__ == "__main__":
    tool = LoadCuratedCSV()
    print(tool.run()[:3])

