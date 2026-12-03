# Rendering of every Europa Universalis V build artefact.
#
# Each function returns the artefacts for one build without touching the
# filesystem, so the shared builder decides where they are written.
#
# Europa Universalis V reads country definitions from the per-region files under
# `in_game/setup/countries/`, and a mod file at the same relative path replaces
# the vanilla one whole. A colour override therefore ships the complete region
# file with only the mapped tags' primary `color` line rewritten, so every
# unmapped country in that file keeps its vanilla block byte-identical and the
# region does not lose tags the mod does not map.

import json
import re

from pathlib import Path

from config import BYTE_ORDER_MARK, ENCODING, ICON_FILENAME, PREVIEW_FILENAME

from games.eu5.config import (COUNTRY_FILE_HEADER_LINES,
                              COUNTRY_FILE_PATHS,
                              COUNTRY_PALETTE_ENTRIES,
                              COUNTRIES_DIRECTORY_PATH,
                              GAME_ID,
                              IS_MULTIPLAYER_SYNCHRONIZED,
                              METADATA_DIRECTORY_NAME,
                              METADATA_FILENAME,
                              MOD_ID,
                              MOD_NAME,
                              MOD_TAGS,
                              MOD_THUMBNAIL_FILENAME,
                              PICTURE_FILENAME,
                              SHORT_DESCRIPTION,
                              SUPPORTED_GAME_VERSION,
                              VANILLA_COUNTRY_NAMES,
                              VANILLA_COUNTRIES_DIR)

from palette import to_decimal_components

# `^color =` matches the primary map colour only: `color2`, `color3`, and
# `unit_color0`..`unit_color2` continue with a character the trailing `\s*=`
# requirement cannot follow, so they are left untouched.
COLOR_VALUE_PATTERN = re.compile(r'^(\s*)color\s*=.*$')


def build_entry_comment(tag: str, entry_name: str, hexadecimal_colour: str,
                        source: str) -> str:
    """Render the provenance comment inserted above a mapped country block."""
    vanilla_name = VANILLA_COUNTRY_NAMES.get(tag, entry_name)

    if vanilla_name == entry_name:
        return f'# {vanilla_name} - {hexadecimal_colour} - {source}'

    return f'# {vanilla_name} (palette: {entry_name}) - {hexadecimal_colour} - {source}'


def render_region_file(file_name: str, palette: dict) -> bytes:
    """Render one region file, rewriting only the mapped tags' color line."""
    file_tags = {tag for tag, path in COUNTRY_FILE_PATHS.items() if path == file_name}
    vanilla_path = VANILLA_COUNTRIES_DIR / file_name
    text = vanilla_path.read_text(encoding=ENCODING, errors='replace').lstrip('\ufeff')

    replacements = {}
    for tag in file_tags:
        entry_name = COUNTRY_PALETTE_ENTRIES[tag]
        if entry_name not in palette:
            raise ValueError(
                f'The tag "{tag}" names the palette entry "{entry_name}", which the palette does not define.')

        source, hexadecimal_colour = palette[entry_name]
        red, green, blue = to_decimal_components(hexadecimal_colour)
        replacements[tag] = (build_entry_comment(tag, entry_name, hexadecimal_colour, source),
                             f'color = rgb {{ {red} {green} {blue} }}')

    lines = list(COUNTRY_FILE_HEADER_LINES)
    awaiting_color = None
    applied = set()

    for line in text.splitlines():
        header = re.match(r'^([A-Z0-9]{3})\s*=\s*\{', line)
        if header and header.group(1) in replacements:
            awaiting_color = header.group(1)
            lines.append(replacements[awaiting_color][0])
            lines.append(line)
            continue

        if awaiting_color is not None:
            colour = COLOR_VALUE_PATTERN.match(line)
            if colour:
                lines.append(f'{colour.group(1)}{replacements[awaiting_color][1]}')
                applied.add(awaiting_color)
                awaiting_color = None
                continue

        if line.strip() == '}':
            awaiting_color = None

        lines.append(line)

    missing = sorted(file_tags - applied)
    if missing:
        raise ValueError(
            f'The vanilla EU5 region file "{file_name}" has no color line for: {", ".join(missing)}.')

    rendered = '\n'.join(lines) + '\n'

    return BYTE_ORDER_MARK + rendered.encode(ENCODING)


def render_metadata_file(version: str) -> bytes:
    """Render the launcher metadata document."""
    metadata = {
        'name': MOD_NAME,
        'id': MOD_ID,
        'version': version,
        'game_id': GAME_ID,
        'picture': PICTURE_FILENAME,
        'supported_game_version': SUPPORTED_GAME_VERSION,
        'short_description': SHORT_DESCRIPTION,
        'tags': MOD_TAGS,
        'relationships': [],
        'game_custom_data': {
            'multiplayer_synchronized': IS_MULTIPLAYER_SYNCHRONIZED,
        },
    }

    return (json.dumps(metadata, indent=2) + '\n').encode(ENCODING)


def render_text_files(palette: dict, version: str) -> dict:
    """Return every rendered text artefact as relative path -> content."""
    artefacts = {
        f'{METADATA_DIRECTORY_NAME}/{METADATA_FILENAME}': render_metadata_file(version),
    }

    for file_name in sorted(set(COUNTRY_FILE_PATHS.values())):
        artefacts[f'{COUNTRIES_DIRECTORY_PATH}/{file_name}'] = render_region_file(file_name, palette)

    return artefacts


def render_asset_files(source_directory_path: Path) -> dict:
    """Return every copied asset as destination relative path -> source path."""
    return {
        MOD_THUMBNAIL_FILENAME: source_directory_path / ICON_FILENAME,
        f'{METADATA_DIRECTORY_NAME}/{PICTURE_FILENAME}': source_directory_path / PREVIEW_FILENAME,
    }