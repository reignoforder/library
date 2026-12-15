# library

The registry of mods that [Zeppelin](../zeppelin) installs into
[Tome](../tome). Think Homebrew's formulae: a list of what exists, where each
release lives and what it must hash to. It holds no mod files.

**Status:** the format is drafted (`docs/FORMAT.md`, `schema/`); the tooling
and CI (`tools/`) are not built yet. Private until it's stable.

## Adding a mod (once it's open)

1. Sign your mod (Tome's `sdk/support/tome_sign.py`, or `tome_package(SIGN_KEY)`)
   and publish its `.tome` somewhere with a stable https URL.
2. Add `mods/<id>/mod.json` (with your public key as `signer`) and
   `mods/<id>/<version>.json` (the URL, SHA-256 and size of the file). See
   `examples/mods/example-mod/`.
3. Open a pull request. CI downloads the file and checks everything in
   `docs/FORMAT.md` ("What CI checks on a submission").

Unsigned mods aren't accepted; they can still be put into Tome's `mods`
folder by hand.

## Files

- `docs/FORMAT.md`: the format, the signing, and what clients must do.
- `schema/`: JSON Schemas.
- `examples/`: sample files (not real mods; the keys and hashes are placeholders).
- `tools/check_schemas.py`: checks the schemas against the examples and a list of mistakes.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The format is in [docs/FORMAT.md](docs/FORMAT.md).

## License

MIT, see [LICENSE](LICENSE). It covers the files in this repository, not the mods it lists: each keeps its own license.
