#!/usr/bin/env python3
"""Validate the shape of an MCP server package manifest.

Checks a name, a version, and a tools list where every tool has a
name, a description, and an input schema object. Accepts inputSchema
or input_schema. This checks shape only. It runs nothing.

Exit codes: 0 valid, 1 invalid, 2 bad usage.
"""
import argparse
import json
import re
import sys
from pathlib import Path


def validate_manifest(data):
    errors = []
    if not isinstance(data, dict):
        return ["manifest must be a JSON object"]
    name = data.get("name", "")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", name or ""):
        errors.append("name must be lowercase letters, digits, dot, dash or underscore")
    version = str(data.get("version", ""))
    if not re.fullmatch(r"\d+\.\d+\.\d+([-.+][0-9A-Za-z.-]+)?", version):
        errors.append("version must look like 1.2.3, got %r" % version)
    tools = data.get("tools")
    if not isinstance(tools, list) or not tools:
        errors.append("tools must be a non-empty list")
        return errors
    seen = set()
    for index, tool in enumerate(tools):
        label = "tools[%d]" % index
        if not isinstance(tool, dict):
            errors.append("%s must be an object" % label)
            continue
        tool_name = tool.get("name", "")
        if not isinstance(tool_name, str) or not tool_name.strip():
            errors.append("%s.name is missing" % label)
        elif tool_name in seen:
            errors.append("%s.name %r is duplicated" % (label, tool_name))
        else:
            seen.add(tool_name)
        if not str(tool.get("description", "")).strip():
            errors.append("%s.description is missing" % label)
        schema = tool.get("inputSchema", tool.get("input_schema"))
        if not isinstance(schema, dict):
            errors.append("%s input schema must be an object" % label)
        else:
            if schema.get("type", "object") != "object":
                errors.append("%s input schema type must be object" % label)
            properties = schema.get("properties", {})
            if not isinstance(properties, dict):
                errors.append("%s input schema properties must be an object" % label)
            required = schema.get("required", [])
            if not isinstance(required, list):
                errors.append("%s input schema required must be a list" % label)
            else:
                for field in required:
                    if field not in properties:
                        errors.append(
                            "%s required field %r is not in properties"
                            % (label, field))
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("manifest", help="manifest JSON file")
    args = parser.parse_args(argv)
    try:
        data = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("ERROR cannot read manifest: %s" % exc)
        return 1
    errors = validate_manifest(data)
    for error in errors:
        print("ERROR %s: %s" % (args.manifest, error))
    if errors:
        print("FAIL %d problem(s)" % len(errors))
        return 1
    print("PASS %s version %s, %d tool(s)"
          % (data["name"], data["version"], len(data["tools"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
