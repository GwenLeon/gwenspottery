"""Static checks for scripts/make_social_crops.py and its README.

The script is never imported or executed here. It is parsed with ast and
read as text. The crop result itself is checked after the owner's run in
tests/test_social_jpegs_2026_12_14.py.
"""

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "make_social_crops.py"
README = ROOT / "scripts" / "README_social_crops.md"


def script_source():
    return SCRIPT.read_text(encoding="utf-8")


def script_tree():
    return ast.parse(script_source())


def top_level_value(name):
    for node in script_tree().body:
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == name
            for target in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError(f"{name} fehlt im Skript")


def function_node(name):
    for node in script_tree().body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    raise AssertionError(f"Funktion {name} fehlt im Skript")


def attribute_names():
    return {
        node.attr for node in ast.walk(script_tree()) if isinstance(node, ast.Attribute)
    }


def test_script_parses_and_exists():
    assert SCRIPT.is_file()
    script_tree()


def test_pillow_is_imported_only_inside_main():
    for node in script_tree().body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [alias.name for alias in node.names]
            module = getattr(node, "module", "") or ""
            assert not any(n.startswith("PIL") for n in names + [module]), node.lineno
    main_imports = [
        node.module
        for node in ast.walk(function_node("main"))
        if isinstance(node, ast.ImportFrom)
    ]
    assert "PIL" in main_imports


def test_main_guard_present():
    guards = [
        node
        for node in script_tree().body
        if isinstance(node, ast.If)
        and isinstance(node.test, ast.Compare)
        and isinstance(node.test.left, ast.Name)
        and node.test.left.id == "__name__"
        and [c.value for c in node.test.comparators] == ["__main__"]
    ]
    assert guards


def test_source_pattern_accepts_only_keramik_and_hero_images():
    pattern = top_level_value("SOURCE_PATTERN")
    allowed = [
        "Bilder/keramik-becher-schilfgruen.jpeg",
        "Bilder/keramik-set-16-teilig-nordsee.jpeg",
        "Bilder/hero_keramik.jpg",
    ]
    rejected = [
        "Bilder/keramik-becher.png",
        "Bilder/LogoV1.jpg",
        "Bilder/social/keramik-becher-schilfgruen.jpeg",
        "Bilder/../keramik-becher.jpeg",
        "Bilder/keramik-becher.jpeg.exe",
        "Bilder/keramik-becher.jpeg\n",
        "MARKETING/schedule/2026-12-14.json",
    ]
    for media in allowed:
        assert re.fullmatch(pattern, media), media
    for media in rejected:
        assert not re.fullmatch(pattern, media), media


def test_jpeg_quality_is_90_and_used_when_saving():
    assert top_level_value("JPEG_QUALITY") == 90
    saves = [
        node
        for node in ast.walk(script_tree())
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "save"
    ]
    assert saves
    keywords = {kw.arg: kw.value for kw in saves[0].keywords}
    assert isinstance(keywords.get("quality"), ast.Name)
    assert keywords["quality"].id == "JPEG_QUALITY"


def test_crop_is_fill_then_centre_without_padding():
    source = script_source()
    assert "cover_size(" in source
    assert "centre_box(" in source
    assert "TARGET_SIZE = (1080, 1350)" in source
    # Fill and centre crop only. No padding, paste or thumbnail, which keep borders.
    assert not {"paste", "thumbnail", "pad", "expand"} & attribute_names()


def test_camera_orientation_is_applied_before_conversion():
    assert "exif_transpose" in attribute_names()


def test_writes_only_to_social_folder():
    assert 'OUT_DIR = ROOT / "Bilder" / "social"' in script_source()
    assert "json.dump" not in script_source()
    assert not {
        "unlink",
        "rename",
        "replace",
        "remove",
        "rmdir",
        "write_text",
        "write_bytes",
    } & attribute_names()


def test_output_containment_check_present():
    source = script_source()
    assert "target.resolve().parent != OUT_DIR.resolve()" in source


def test_schedule_is_opened_read_only():
    source = script_source()
    assert "SCHEDULE.open(encoding=" in source
    assert "json.dump" not in source


def test_script_does_not_use_forbidden_modules():
    tree = script_tree()
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name for alias in node.names)
        if isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module)
    assert not imported & {"subprocess", "shutil", "os", "urllib", "requests"}


def test_readme_names_the_exact_command_and_pillow():
    text = README.read_text(encoding="utf-8")
    assert "python3 scripts/make_social_crops.py" in text
    assert "Pillow" in text


def test_readme_marks_handoff_and_names_follow_up_test():
    text = README.read_text(encoding="utf-8")
    assert "Handoff" in text
    assert "Gwen führt" in text
    assert "tests/test_social_jpegs_2026_12_14.py" in text
    assert "Ich führe ihn selbst aus" not in text
    assert "Ich starte den Zuschnitt" not in text


def test_readme_has_no_dashes_as_punctuation():
    text = README.read_text(encoding="utf-8")
    prose = re.sub(r"`[^`]*`", "", text)
    assert "—" not in text and "–" not in text
    assert "-" not in prose


def test_readme_uses_ich_voice():
    text = README.read_text(encoding="utf-8")
    assert re.search(r"\bIch\b", text)


