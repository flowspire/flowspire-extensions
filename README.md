# Flowspire Extensions

This repository is the public metadata catalog used by Flowspire's Extensions page. It follows the mapping-repository model: a versioned JSON index is the source of truth, and Flowspire reads it from the repository's raw content endpoint.

## Catalog

The current catalog lives in [catalog.json](catalog.json). Flowspire should read:

`https://raw.githubusercontent.com/flowspire/flowspire-extensions/main/catalog.json`

The top-level object contains a `schema_version` and an `extensions` array. Each entry contains:

- `id`: stable, lowercase kebab-case identifier
- `name`: display name
- `version`: semantic version
- `kind`: short category
- `description`: one-line summary
- `author`: publisher name
- `source_url`: project or source page
- `logo_url`: optional HTTPS URL to an SVG or raster logo
- `background_url`: optional HTTPS URL to an SVG or raster card background
- `socials`: optional list of `{ "label", "url" }` links, such as a community or social profile

Keep artwork in the repository under `assets/<extension-id>/` and use the raw-content URL in the catalog. Keep descriptions concise and all links on HTTPS. IDs must be unique. Flowspire preserves installation choices by ID, so do not rename or reuse an ID for a different extension.

## Contributing

Add or update an entry in `catalog.json` and open a pull request. Keep the JSON valid and include all required fields. The catalog describes extensions; it does not host executable extension packages.