# Registry of the Standardised Country Colours game editions the build supports.
#
# To add a game, drop a module beside `victoria3.py` that exposes a single
# `EDITION` value and register it in `EDITIONS` below.

from games.base import GameEdition
from games.eu5 import EDITION as EU5_EDITION
from games.hoi4 import EDITION as HOI4_EDITION
from games.imperator import EDITION as IMPERATOR_EDITION
from games.victoria3 import EDITION as VICTORIA3_EDITION

EDITIONS = {
    EU5_EDITION.key: EU5_EDITION,
    HOI4_EDITION.key: HOI4_EDITION,
    IMPERATOR_EDITION.key: IMPERATOR_EDITION,
    VICTORIA3_EDITION.key: VICTORIA3_EDITION,
}
