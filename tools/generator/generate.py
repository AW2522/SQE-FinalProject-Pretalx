#!/usr/bin/env python3
"""OpenAPI-driven Equivalence Partitioning (EP) & 3-Point BVA Test Data Generator.

Reads an OpenAPI 3.x YAML specification and generates valid/invalid EP classes and
3-point BVA test cases (just below, exactly at, just above each limit) for every
input field in the configured request schemas.

Each generated case includes:
  - schema: OpenAPI schema name
  - field: property name
  - technique: "EP" or "BVA"
  - class_or_boundary: descriptive label
  - omit: True if the field should be omitted from the payload
  - value: generated value (when omit is False)
  - expected_outcome: "accept" or "reject"
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SPEC = REPO_ROOT / "api" / "openapi.yaml"
DEFAULT_OUT_DIR = REPO_ROOT / "generated"


def resolve_schema(spec: dict[str, Any], prop: dict[str, Any]) -> dict[str, Any]:
    """Resolve top-level $ref or allOf references inside components.schemas."""
    schemas = spec.get("components", {}).get("schemas", {})
    if "$ref" in prop:
        ref_name = prop["$ref"].split("/")[-1]
        merged = dict(schemas.get(ref_name, {}))
        for k, v in prop.items():
            if k != "$ref":
                merged[k] = v
        return merged
    if "allOf" in prop:
        merged: dict[str, Any] = {}
        for item in prop["allOf"]:
            merged.update(resolve_schema(spec, item))
        for k, v in prop.items():
            if k != "allOf":
                merged[k] = v
        return merged
    return prop


def _valid_baseline_for_field(prop: dict[str, Any]) -> Any:
    """Return a minimal valid value for a resolved property schema."""
    if "enum" in prop:
        return prop["enum"][0]
    ptype = prop.get("type")
    if ptype == "string":
        min_len = prop.get("minLength", 1)
        length = max(1, min_len)
        if "maxLength" in prop:
            length = min(length, prop["maxLength"])
        return "a" * length
    if ptype == "integer":
        return prop.get("minimum", 1)
    if ptype == "boolean":
        return False
    if ptype == "array":
        return []
    return "sample"


def generate_cases_for_field(
    schema_name: str,
    field_name: str,
    prop: dict[str, Any],
    is_required: bool,
) -> list[dict[str, Any]]:
    """Generate EP and 3-point BVA cases for a single schema property."""
    cases: list[dict[str, Any]] = []
    ptype = prop.get("type")
    nullable = bool(prop.get("nullable", False))

    def add(technique: str, label: str, value: Any, outcome: str, omit: bool = False) -> None:
        cases.append(
            {
                "schema": schema_name,
                "field": field_name,
                "technique": technique,
                "class_or_boundary": label,
                "omit": omit,
                "value": value,
                "expected_outcome": outcome,
            }
        )

    # Required vs Optional (missing field)
    if is_required:
        add("EP", "ep_invalid_missing_required", None, "reject", omit=True)
    else:
        add("EP", "ep_valid_optional_omitted", None, "accept", omit=True)

    # Null handling
    if nullable:
        add("EP", "ep_valid_null", None, "accept")
    else:
        add("EP", "ep_invalid_null", None, "reject")

    # Enum handling
    if "enum" in prop:
        for val in prop["enum"]:
            add("EP", f"ep_valid_enum_{val}", val, "accept")
        add("EP", "ep_invalid_enum", "__INVALID_ENUM__", "reject")
        return cases

    # String handling (EP + 3-point BVA on minLength & maxLength)
    if ptype == "string":
        min_len = prop.get("minLength")
        max_len = prop.get("maxLength")

        if min_len is not None:
            if min_len > 0:
                add("BVA", f"bva_below_minLength_{min_len}", "x" * (min_len - 1), "reject")
            add("BVA", f"bva_at_minLength_{min_len}", "x" * min_len, "accept")
            if max_len is None or min_len + 1 <= max_len:
                add("BVA", f"bva_above_minLength_{min_len}", "x" * (min_len + 1), "accept")
        else:
            add("EP", "ep_valid_nonempty_string", "valid text", "accept")
            add("EP", "ep_valid_empty_string", "", "accept")

        if max_len is not None:
            if min_len is None or max_len - 1 >= min_len:
                add("BVA", f"bva_below_maxLength_{max_len}", "x" * (max_len - 1), "accept")
            add("BVA", f"bva_at_maxLength_{max_len}", "x" * max_len, "accept")
            add("BVA", f"bva_above_maxLength_{max_len}", "x" * (max_len + 1), "reject")

        return cases

    # Integer handling (EP + 3-point BVA on minimum & maximum)
    if ptype == "integer":
        minimum = prop.get("minimum")
        maximum = prop.get("maximum")

        if minimum is not None:
            add("BVA", f"bva_below_minimum_{minimum}", minimum - 1, "reject")
            add("BVA", f"bva_at_minimum_{minimum}", minimum, "accept")
            if maximum is None or minimum + 1 <= maximum:
                add("BVA", f"bva_above_minimum_{minimum}", minimum + 1, "accept")

        if maximum is not None:
            if minimum is None or maximum - 1 >= minimum:
                add("BVA", f"bva_below_maximum_{maximum}", maximum - 1, "accept")
            add("BVA", f"bva_at_maximum_{maximum}", maximum, "accept")
            add("BVA", f"bva_above_maximum_{maximum}", maximum + 1, "reject")

        if minimum is None and maximum is None:
            add("EP", "ep_valid_integer", 1, "accept")

        add("EP", "ep_invalid_type_string", "not-an-integer", "reject")
        return cases

    # Boolean handling
    if ptype == "boolean":
        add("EP", "ep_valid_true", True, "accept")
        add("EP", "ep_valid_false", False, "accept")
        add("EP", "ep_invalid_type_string", "not-a-boolean", "reject")
        return cases

    # Array handling
    if ptype == "array":
        add("EP", "ep_valid_empty_array", [], "accept")
        add("EP", "ep_invalid_type_string", "not-an-array", "reject")
        return cases

    return cases


def generate_all(spec_path: Path, out_dir: Path) -> dict[str, Any]:
    """Parse OpenAPI YAML and write generated JSON files to out_dir."""
    with spec_path.open("r", encoding="utf-8") as fh:
        spec = yaml.safe_load(fh)

    out_dir.mkdir(parents=True, exist_ok=True)
    schemas = spec.get("components", {}).get("schemas", {})
    target_schemas = [
        "SubmissionCreateRequest",
        "SubmissionPatchRequest",
        "ReviewCreateRequest",
    ]

    summary: dict[str, Any] = {"spec": str(spec_path), "schemas": {}}

    for schema_name in target_schemas:
        schema_def = schemas.get(schema_name, {})
        required_fields = set(schema_def.get("required", []))
        properties = schema_def.get("properties", {})

        baseline: dict[str, Any] = {}
        for fname, raw_prop in properties.items():
            if fname in required_fields:
                baseline[fname] = _valid_baseline_for_field(resolve_schema(spec, raw_prop))

        all_cases: list[dict[str, Any]] = []
        for fname, raw_prop in properties.items():
            resolved = resolve_schema(spec, raw_prop)
            all_cases.extend(
                generate_cases_for_field(
                    schema_name=schema_name,
                    field_name=fname,
                    prop=resolved,
                    is_required=(fname in required_fields),
                )
            )

        out_file = out_dir / f"{schema_name}.json"
        payload = {
            "schema": schema_name,
            "required_fields": sorted(required_fields),
            "valid_baseline": baseline,
            "total_cases": len(all_cases),
            "cases": all_cases,
        }
        out_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        summary["schemas"][schema_name] = {
            "file": out_file.name,
            "total_cases": len(all_cases),
            "accept_cases": sum(1 for c in all_cases if c["expected_outcome"] == "accept"),
            "reject_cases": sum(1 for c in all_cases if c["expected_outcome"] == "reject"),
        }

    (out_dir / "manifest.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate EP & 3-point BVA test data from OpenAPI YAML.")
    parser.add_argument("--spec", type=Path, default=DEFAULT_SPEC, help="Path to openapi.yaml")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output directory for JSON files")
    args = parser.parse_args()

    summary = generate_all(args.spec, args.out_dir)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
