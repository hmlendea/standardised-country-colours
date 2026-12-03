# Build configuration that is specific to the Europa Universalis V edition.
#
# Identity, output layout, and the palette mapping for every shipped tag live
# here. Shared values are imported from the top-level `config` module.

from pathlib import Path

from config import VANILLA_DIRECTORY_NAME

# --- Identity ---

EDITION_KEY = 'eu5'
OUTPUT_GROUP = 'eu5'
MOD_FOLDER_NAME = 'standardised-country-colours'
MOD_NAME = 'Standardised Country Colours'
MOD_ID = 'ro.nucilandia.standardised-country-colours.eu5'
GAME_ID = 'eu5'
SUPPORTED_GAME_VERSION = '1.4.*'
SHORT_DESCRIPTION = 'Standardised map colours for selectable countries'
MOD_TAGS = ['Map', 'Historical']
IS_MULTIPLAYER_SYNCHRONIZED = True

# --- Output artwork ---

# The artwork inputs are shared by every edition (`src/icon.png` and
# `src/preview.png`); only the names used inside the mod folder differ.
MOD_THUMBNAIL_FILENAME = 'thumbnail.png'
PICTURE_FILENAME = 'thumbnail.png'

# --- Vanilla paths ---

# Europa Universalis V reads every country definition from a single per-region
# file under `in_game/setup/countries/`, and a mod file at the same relative
# path replaces the vanilla one whole. A colour override must therefore carry
# over every other block of the file it ships, or the region loses the tags the
# mod does not map.
#
# The required vanilla files are vendored under `vanilla/eu5/`, so the build
# never reads the game installation and stays reproducible everywhere.
REPOSITORY_ROOT_PATH = Path(__file__).resolve().parents[3]
VANILLA_EDITION_DIR = REPOSITORY_ROOT_PATH / VANILLA_DIRECTORY_NAME / EDITION_KEY
VANILLA_COUNTRIES_DIR = VANILLA_EDITION_DIR / 'setup' / 'countries'

# --- Output paths ---

# Europa Universalis V identifies a mod solely by the `.metadata` folder; unlike
# CK3, Stellaris, and Imperator: Rome there is no sibling `.mod` descriptor.
METADATA_DIRECTORY_NAME = '.metadata'
METADATA_FILENAME = 'metadata.json'
COUNTRY_FILE_ENCODING = 'utf-8-sig'
SETUP_TOP_FOLDER_NAME = 'in_game'
COUNTRIES_DIRECTORY_PATH = f'{SETUP_TOP_FOLDER_NAME}/setup/countries'

# --- Content header ---

# `setup/countries/` files must be UTF-8 with a byte-order mark; without it some
# parsers skip the file. The header is emitted above each shipped region file so
# the override is self-documenting, and every unmapped block is preserved.
COUNTRY_FILE_HEADER_LINES = [
    '# Standardised Country Colours',
    '#',
    '# Replaces the map colour of the mapped countries in this file with the',
    '# standardised value documented in src/colours.md. Every other country in',
    '# the file keeps its vanilla block unchanged.',
    '#',
    '# Each mapped block records the vanilla country name, the hexadecimal palette',
    '# colour, and the palette source. Where the palette entry name differs from',
    '# the vanilla name, the palette name is appended in parentheses. Europa',
    '# Universalis V exposes a primary and a secondary map colour, so only the',
    '# primary `color` key is rewritten.',
]

# --- Country mappings ---

# Every shipped tag, mapped to the palette entry that supplies its colour. The
# palette is the external Standardised Country Colours table; a tag is chosen so
# the palette entry name matches the country's vanilla localised name, or so the
# palette entry clearly denotes the same country under another name.
COUNTRY_PALETTE_ENTRIES = {
    'ACH': 'Achaea',
    'ALB': 'Albania',
    'ALG': 'Algeria',
    'ALN': 'Alania',
    'ALT': 'Altai',
    'AQN': 'Aquitaine',
    'ARA': 'Aragon',
    'ARM': 'Armenia',
    'ATH': 'Athens',
    'ATU': 'Asturias',
    'BDE': 'Baden',
    'BEI': 'Brunei',
    'BEN': 'Benin',
    'BLN': 'Bolaang',
    'BNY': 'Bunyoro',
    'BOH': 'Czechia',
    'BOS': 'Bosnia',
    'BOW': 'Bowontehu',
    'BRI': 'Brittany',
    'BRT': 'Buryatia',
    'BRY': 'Bryansk',
    'BSG': 'Busoga',
    'BTN': 'Buton',
    'BTU': 'Butuan',
    'BUG': 'Buganda',
    'BUL': 'Bulgaria',
    'BUR': 'Burgundy',
    'BUU': 'Burundi',
    'BYZ': 'Eastern Roman Empire',
    'CAS': 'Castille',
    'CAT': 'Catalonia',
    'CBD': 'Cabinda',
    'CHH': 'Chiang Hung',
    'CHI': 'China',
    'CIR': 'Adygea',
    'CNN': 'Connacht',
    'CNT': 'Cainta',
    'COR': 'Corsica',
    'CRH': 'Carinthia',
    'CRI': 'Crimea',
    'CRN': 'Cornwall',
    'CRO': 'Croatia',
    'CUA': 'Charrúa',
    'CYP': 'Cyprus',
    'DAH': 'Benin',
    'DAI': 'Vietnam',
    'DAN': 'Denmark',
    'ENG': 'England',
    'EPI': 'Epirus',
    'ETH': 'Ethiopia',
    'FIN': 'Finland',
    'FLA': 'Flanders',
    'FRA': 'France',
    'FRI': 'Frisia',
    'GEN': 'Genoa',
    'GEO': 'Georgia',
    'GLR': 'Glarus',
    'GRL': 'Greenland',
    'HAB': 'Austria',
    'HUN': 'Hungary',
    'JAP': 'Japan',
    'JNG': 'Junagadh',
    'KHM': 'Khmer',
    'KOR': 'Korea',
    'KOJ': 'Jerusalem',
    'KUR': 'Courland',
    'LIT': 'Lithuania',
    'LON': 'Leon',
    'LUX': 'Luxembourg',
    'MAL': 'Mali',
    'MAM': 'Egypt',
    'MGE': 'Mongolia',
    'MLO': 'Milan',
    'MOR': 'Morocco',
    'MPC': 'Mapuche',
    'MVA': 'Slovakia',
    'NAP': 'Naples',
    'NAV': 'Navarra',
    'NOR': 'Norway',
    'NRM': 'Normandy',
    'PAP': 'Vatican',
    'PGS': 'Caboloan',
    'PIS': 'Pisa',
    'POL': 'Poland',
    'POR': 'Portugal',
    'PRM': 'Perm',
    'RGG': 'Reggio',
    'SAV': 'Savoy',
    'SCO': 'Scotland',
    'SER': 'Serbia',
    'SIC': 'Sicily',
    'SMO': 'Smolensk',
    'SON': 'Songhai',
    'STG': 'St Gallen',
    'SWE': 'Sweden',
    'SWI': 'Switzerland',
    'TIM': 'Timurid Empire',
    'TRA': 'Transylvania',
    'TRE': 'Trebizond',
    'TUR': 'Turkey',
    'VEN': 'Venice',
    'VLR': 'Vladimir',
    'WAL': 'Romania',
    'WLS': 'Wales',
    'ZUR': 'Zurich',
}

# The vanilla region file each tag is defined in. Europa Universalis V groups
# country definitions by region, so the override must land in the same file the
# tag already reads.
COUNTRY_FILE_PATHS = {
    'ALG': 'maghreb.txt',
    'BLN': 'indonesia.txt',
    'BNY': 'east_africa.txt',
    'BOW': 'indonesia.txt',
    'BSG': 'east_africa.txt',
    'BTN': 'indonesia.txt',
    'BTU': 'indonesia.txt',
    'CAT': 'iberia.txt',
    'CBD': 'east_africa.txt',
    'CHH': 'east_asia.txt',
    'CNT': 'indonesia.txt',
    'CUA': 'chaco.txt',
    'DAH': 'west_africa.txt',
    'PGS': 'indonesia.txt',
    'ACH': 'balkans.txt',
    'ALB': 'balkans.txt',
    'ALN': 'caucasus.txt',
    'ALT': 'siberia.txt',
    'AQN': 'france.txt',
    'ARA': 'iberia.txt',
    'ARM': 'caucasus.txt',
    'ATH': 'balkans.txt',
    'ATU': 'iberia.txt',
    'BDE': 'south_germany.txt',
    'BEI': 'indonesia.txt',
    'BEN': 'west_africa.txt',
    'BOH': 'south_germany.txt',
    'BOS': 'balkans.txt',
    'BRI': 'france.txt',
    'BRT': 'siberia.txt',
    'BRY': 'russia.txt',
    'BUG': 'east_africa.txt',
    'BUL': 'balkans.txt',
    'BUR': 'france.txt',
    'BUU': 'east_africa.txt',
    'BYZ': 'balkans.txt',
    'CAS': 'iberia.txt',
    'CHI': 'east_asia.txt',
    'CIR': 'caucasus.txt',
    'CNN': 'british_isles.txt',
    'COR': 'italy.txt',
    'CRH': 'south_germany.txt',
    'CRI': 'steppes.txt',
    'CRN': 'british_isles.txt',
    'CRO': 'balkans.txt',
    'CUA': 'chaco.txt',
    'CYP': 'anatolia.txt',
    'DAI': 'south_east_asia.txt',
    'DAN': '_scandinavia.txt',
    'ENG': 'british_isles.txt',
    'EPI': 'balkans.txt',
    'ETH': 'horn_of_africa.txt',
    'FIN': '_scandinavia.txt',
    'FLA': 'lowlands.txt',
    'FRA': 'france.txt',
    'FRI': 'lowlands.txt',
    'GEN': 'italy.txt',
    'GEO': 'caucasus.txt',
    'GLR': 'south_germany.txt',
    'GRL': '_scandinavia.txt',
    'HAB': 'south_germany.txt',
    'HUN': 'carpathia.txt',
    'JAP': 'east_asia.txt',
    'JNG': 'india.txt',
    'KHM': 'south_east_asia.txt',
    'KOR': 'east_asia.txt',
    'KOJ': 'crescent.txt',
    'KUR': 'baltics.txt',
    'LIT': 'baltics.txt',
    'LON': 'iberia.txt',
    'LUX': 'lowlands.txt',
    'MAL': 'west_africa.txt',
    'MAM': 'egypt.txt',
    'MGE': 'steppes.txt',
    'MLO': 'italy.txt',
    'MOR': 'maghreb.txt',
    'MPC': 'chaco.txt',
    'MVA': 'south_germany.txt',
    'NAP': 'italy.txt',
    'NAV': 'iberia.txt',
    'NOR': '_scandinavia.txt',
    'NRM': 'france.txt',
    'PAP': 'italy.txt',
    'PIS': 'italy.txt',
    'POL': 'poland.txt',
    'POR': 'iberia.txt',
    'PRM': 'russia.txt',
    'RGG': 'italy.txt',
    'SAV': 'france.txt',
    'SCO': 'british_isles.txt',
    'SER': 'balkans.txt',
    'SIC': 'italy.txt',
    'SMO': 'russia.txt',
    'SON': 'west_africa.txt',
    'STG': 'south_germany.txt',
    'SWE': '_scandinavia.txt',
    'SWI': 'south_germany.txt',
    'TIM': 'east_asia.txt',
    'TRA': 'carpathia.txt',
    'TRE': 'anatolia.txt',
    'TUR': 'anatolia.txt',
    'VEN': 'italy.txt',
    'VLR': 'russia.txt',
    'WAL': 'carpathia.txt',
    'WLS': 'british_isles.txt',
    'ZUR': 'south_germany.txt',
}

# Tags whose vanilla localised name differs from the palette entry name. The
# difference is recorded in each block's comment as `(palette: <entry>)`.
VANILLA_COUNTRY_NAMES = {
    'BOH': 'Bohemia',
    'BYZ': 'Byzantium',
    'CAS': 'Castile',
    'CIR': 'Circassia',
    'CUA': 'Charrua',
    'DAI': 'Dai Viet',
    'JNG': 'Junagarh',
    'KOR': 'Goryeo',
    'LON': 'León',
    'MVA': 'Moravia',
    'NAV': 'Navarre',
    'STG': 'St. Gallen',
    'TIM': 'Timurid',
    'TUR': 'Ottomans',
    'WAL': 'Wallachia',
    'ZUR': 'Zürich',
}