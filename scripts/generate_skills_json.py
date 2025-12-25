#!/usr/bin/env python3
"""
Generate skills.json from skill directories.

This script scans the skill/ directory and generates a skills.json file
with the proper schema structure.

Usage:
    python generate_skills_json.py [output-path]

Example:
    python generate_skills_json.py
    python generate_skills_json.py ./skills.json
"""

import json
import sys
from pathlib import Path
import re


def parse_frontmatter(file_path):
    """Parse YAML frontmatter from a markdown file."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Check if file has frontmatter (starts with ---)
    if not content.startswith("---"):
        return {}

    # Find the end of frontmatter (second ---)
    end_marker = content.find("---", 3)
    if end_marker == -1:
        return {}

    frontmatter_text = content[3:end_marker].strip()

    # Parse simple key-value pairs
    frontmatter = {}
    for line in frontmatter_text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            frontmatter[key.strip()] = value.strip()

    return frontmatter


def generate_skills_json(skill_dir="skill", output_path="skills.json"):
    """
    Generate skills.json from skill directories.

    Args:
        skill_dir: Path to the skill directory
        output_path: Path for the output skills.json file

    Returns:
        Number of skills processed, or -1 if error
    """
    skill_path = Path(skill_dir)

    if not skill_path.exists():
        print(f"❌ Error: Skill directory not found: {skill_path}")
        return -1

    skills = []

    for skill_folder in sorted(skill_path.iterdir()):
        # Skip .gitkeep and non-directories
        if not skill_folder.is_dir() or skill_folder.name == ".gitkeep":
            continue

        skill_md = skill_folder / "SKILL.md"
        if not skill_md.exists():
            print(f"⚠️  Warning: SKILL.md not found in {skill_folder.name}, skipping")
            continue

        # Parse frontmatter
        frontmatter = parse_frontmatter(skill_md)

        # Extract required fields
        name = frontmatter.get("name", skill_folder.name)
        description = frontmatter.get("description", "No description provided")
        version = frontmatter.get("version", "0.1.0")
        author = frontmatter.get("author", "unknown")
        tags = frontmatter.get("tags", [])

        # Parse tags if they're a comma-separated string
        if isinstance(tags, str):
            tags = [tag.strip() for tag in tags.split(",") if tag.strip()]

        skill_entry = {
            "name": name,
            "description": description,
            "version": version,
            "author": author,
            "tags": tags,
            "path": f"skill/{skill_folder.name}",
        }

        skills.append(skill_entry)
        print(f"✅ Processed: {skill_folder.name}")

    # Generate the final JSON structure
    skills_json = {"schema_version": "1.0", "skills": skills}

    # Write to output file
    output = Path(output_path)
    with open(output, "w", encoding="utf-8") as f:
        json.dump(skills_json, f, indent=2)

    print(f"\n📝 Generated {output_path}")
    print(f"   Schema version: {skills_json['schema_version']}")
    print(f"   Total skills: {len(skills)}")

    return len(skills)


def main():
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        output_path = "skills.json"

    print("🔍 Generating skills.json from skill directories...\n")

    result = generate_skills_json(output_path=output_path)

    if result >= 0:
        print(f"\n✅ Successfully generated skills.json with {result} skills")
        sys.exit(0)
    else:
        print("\n❌ Failed to generate skills.json")
        sys.exit(1)


if __name__ == "__main__":
    main()
