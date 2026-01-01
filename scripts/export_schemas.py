import json
import os
from pathlib import Path
from app import schemas

def export_schemas():
    """Export JSON schemas from Pydantic models to public/schemas directory."""
    output_dir = Path(__file__).parent.parent / "public" / "schemas"
    output_dir.mkdir(parents=True, exist_ok=True)

    schema_models = {
        "church_info": schemas.ChurchInfo,
        "fellowships": schemas.Fellowships,
        "history": schemas.History,
        "ministries": schemas.Ministries,
        "sermons": schemas.Sermons
    }

    for name, model in schema_models.items():
        schema = model.model_json_schema()
        file_path = output_dir / f"{name}.schema.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(schema, f, indent=2, ensure_ascii=False)
        print(f"Exported {file_path}")

if __name__ == "__main__":
    export_schemas()
