# Repository overview

## Purpose

Assign one standardised map colour to each mapped country in Europa Universalis V, Hearts of Iron IV, Imperator: Rome, and Victoria 3, applying the cross-game Standardised Country Colours palette so that the world map is legible and historically suggestive rather than a patchwork of near-identical hues.

## Scope

The repository owns exactly three things:

1. the build inputs — the shared palette snapshot and the per-game configuration — that render country colour overrides setting a `color` key on the mapped vanilla country blocks of each game;
2. the launcher metadata that makes the built folder a discoverable mod for each game;
3. the build, documentation, licence, and release workflows that render, package, and publish the folder.

The country-definition file and the metadata are rendered by `scripts/build.py` from the palette snapshot in `src/colours.md`, the hardcoded mappings in `scripts/games/<game>/config.py`, and the rendering in `scripts/games/<game>/render.py`. The rendered folder is build output and is never committed.

## What the mod changes

| Changed | Detail |
|---------|--------|
| Country map colour | The `color` key of every mapped country definition |
| Nothing else | Tier, country type, cultures, capital, religion, regnal numbers, unit colours, flag definitions, coat of arms |

## What the mod deliberately does not change

| Surface | Why |
|---------|-----|
| Unit colours | `primary_unit_color`, `secondary_unit_color`, and `tertiary_unit_color` are separate keys, present on only 7 vanilla tags |
| Flags and coats of arms | `common/coat_of_arms` draws from its own `color1`–`color4` keys resolved against `common/named_colors` |
| Secondary palette colour | Victoria 3 stores a single map colour per country; the palette's second column cannot be represented |
| Conditional map colours | `common/dynamic_country_map_colors/00_default.txt` overrides the definition colour at runtime when its triggers match |
| Subject colouring | Governed by the `subject_map_color` game rule |
| Countries outside the 164 | Out of palette scope or not modelled by the game |

## Boundaries

- **Host boundary.** The mod is inert without Victoria 3. Nothing runs, schedules, or listens.
- **Trust boundary.** The shipped text is parsed by the game within the same trust domain as vanilla content. The mod ships no network, credential, or executable logic; the only networked components are the release workflows, which read Steam and Nexus Mods credentials from repository secrets.
- **Version boundary.** `supported_game_version` is `1.15.*`. A tag retired by a future patch must be removed in the same release.
- **Palette boundary.** Colours come from an external curated palette, snapshotted in `src/colours.md`. The build derives the shipped values from that snapshot rather than from game data.

## Entry points

| Entry point | Consumer | Documented in |
|-------------|----------|---------------|
| `.metadata/metadata.json` | Paradox launcher | [components/launcher-metadata.md](./components/launcher-metadata.md) |
| `common/country_definitions/sc_country_colours.txt` | Victoria 3 engine | [components/mod-content.md](./components/mod-content.md) |
| `scripts/build.py` | Maintainer and release workflows | [build-and-deployment.md](./build-and-deployment.md) |
| `.github/workflows/github-release.yml` | GitHub Actions | [components/packaging-and-distribution.md](./components/packaging-and-distribution.md) |
| `.github/workflows/nexus-mods-release.yml` | GitHub Actions | [components/packaging-and-distribution.md](./components/packaging-and-distribution.md) |
| `.github/workflows/steam-workshop-release.yml` | GitHub Actions | [components/packaging-and-distribution.md](./components/packaging-and-distribution.md) |

## Lifecycle position

The mod has no lifecycle of its own. Its content is read at engine start-up and re-evaluated when a country is released or formed. See [state-and-persistence.md](./state-and-persistence.md).

## Success criteria

The mod is functioning correctly when, in a running game:

- the mapped countries show the documented colours;
- no `error.log` line names the shipped file or one of its tags;
- countries released or formed during play show their standardised colour.

## Related documents

- [repository-structure.md](./repository-structure.md) — the tree itself.
- [architecture.md](./architecture.md) — how the pieces relate.
- [colour-mappings.md](./colour-mappings.md) — the shipped set.