#!/usr/bin/env python3
"""Print the camera profiles defined in a GCam AGC 8.4 XML config."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def list_profiles(xml_path: Path) -> list[tuple[str, str]]:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    profiles = []
    for elem in root.findall("string"):
        name = elem.attrib.get("name", "")
        if name.startswith("lib_profile_title_key_") and elem.text:
            profiles.append((name.replace("lib_profile_title_key_", ""), elem.text.strip()))
    return sorted(profiles, key=lambda item: item[0])


def main() -> None:
    default_path = Path(__file__).resolve().parent.parent / "configs" / "riyan-agc84.xml"
    xml_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_path
    if not xml_path.exists():
        raise SystemExit(f"Config not found: {xml_path}")

    profiles = list_profiles(xml_path)
    print(f"Found {len(profiles)} profiles in {xml_path.name}:\n")
    for key, title in profiles:
        print(f"  {key:<6} {title}")


if __name__ == "__main__":
    main()
