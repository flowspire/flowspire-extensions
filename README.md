# Flowspire Extensions

This repository is the public metadata catalog used by Flowspire's Extensions page. It follows the mapping-repository model: a versioned JSON index is the source of truth, and Flowspire reads it from the repository's raw content endpoint.

## Catalog

The current catalog lives in [catalog.json](catalog.json). Flowspire should read:

`https://raw.githubusercontent.com/flowspire/flowspire-extensions/main/catalog.json`

Each extension's artwork lives in `assets/<extension-id>/`:

- `logo.png`: square 128 × 128 PNG
- `background.png`: 1200 × 260 PNG banner

The GitHub Actions artwork check verifies both files exist and match those exact dimensions.

The top-level object contains a `schema_version` and an `extensions` array. Each entry contains:

- `id`: stable, lowercase kebab-case identifier
- `name`: display name
- `version`: semantic version
- `kind`: short category
- `description`: one-line summary
- `author`: publisher name
- `source_url`: project or source page
- `logo_url`: HTTPS URL to the extension's PNG logo
- `background_url`: HTTPS URL to the extension's PNG background
- `socials`: optional list of `{ "label", "url" }` links, such as a community or social profile

Keep links on HTTPS and IDs unique. Flowspire preserves installation choices by ID, so do not rename or reuse an ID for a different extension.

## Contributing

Add or update an entry in `catalog.json`, include its logo and background at the required dimensions, and open a pull request. The catalog describes extensions; it does not host executable extension packages.
