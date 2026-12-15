# Adding a mod

The library lists mods; it doesn't host them. You host the `.tome` anywhere
that serves it over `https://`, sign it, and open a pull request that says
where it is.

## 1. Sign your mod

Every mod must carry a `tome.sig` (Tome's signature over the package's files).
Keep your signing key; **the key is your identity here.** Every later version
must be signed with the same one. If you lose it or it leaks, tell the
maintainers: the key gets revoked and a new one has to be re-approved by hand.

## 2. Add the files

```
mods/<id>/mod.json         once, the first time
mods/<id>/<version>.json   for every release
```

`<id>` and `<version>` are exactly those in your package's `tome.mod.json`.
`docs/FORMAT.md` says what each field means; `examples/mods/example-mod/` is a
complete example. Put your signer key (the one in `tome.sig`, standard base64)
in `mod.json`, and the package's `sha256` and `size` in the version file.

## 3. Open the pull request

CI checks the files against the schemas, then downloads your package and
checks that:

- its size and SHA-256 are what the version file says;
- its `tome.mod.json` agrees with the version file (id, version, game, tome,
  depends, sync);
- its `tome.sig` is valid and made by the key in `mod.json`.

You can run the same checks first with `zep-lib` (from the Zeppelin repo):

```
zep-lib check .
zep-lib check-artifact . <id> <version> path/to/package.tome
```

## Rules

- Only mods (for now; maps and modpacks come later).
- No mod that is malicious, or that hides what it does. Maintainers may refuse
  or revoke anything; a revoked key or version is never installed again.
- Releases are not edited. To fix one, publish a new version. To withdraw one,
  set `"yanked"` in its version file with a reason.
- `license` must be accurate. The mod keeps its own license; this repository's
  license covers only the files in it.
- Players still approve every mod's code in Tome's Mods menu. Being listed is
  not an endorsement of the code.

## Changing someone else's mod

Only that mod's author may add versions to it (the signature enforces this).
Changes to `mod.json` (name, description, links) should come from them too;
maintainers can correct obvious mistakes.
