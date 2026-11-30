# PACE data repository and source provenance

The data directory provides a dedicated location for repository-level source information and preserved data archives. It is designed to keep dataset provenance visible, maintain a clear separation between source materials and derived analysis outputs, and provide a stable reference point for the data used throughout the PACE study.

## Directory contents

- **provenance/** — the canonical DATA_SOURCE_PROVENANCE.csv table, identifying source datasets and their associated provenance details.
- **archives/** — preserved research archives and packaged source materials used for organized data retention.
- **Raw research collections:** numbered S01–S12 folders contain the detailed source records, curated datasets, derived numerical tables, sequence files, figures, and phase-specific supporting materials.

## Data organization principles

Source observations, curated analysis tables, model predictions, and evolutionary-design outputs serve different scientific roles. Their original file names and collection locations provide context for interpreting the records. The provenance table links datasets to their upstream sources, while the numbered supplementary folders organize the detailed materials by research topic.

## Related resources

Use DATA_SOURCES.md for dataset descriptions and endpoint definitions, docs/02_DATA_DICTIONARY.md for common variable conventions, docs/04_ATTRIBUTION_AND_LICENSES.md for source-specific reuse guidance, and SUPPLEMENTARY_INDEX.csv to navigate the complete S01–S12 collection.