# Build Data Tools

`tools/build_data.py` is adapted from `dzxrly/MHST3-NormalOtomonScale` and stores large build-only JSON files as GitHub Release assets instead of Git blobs.

The default build-data files are:

```text
data/rszMHWS.json
data/il2cpp_dump.json
```

They are uploaded to the `build-data` release as:

```text
rszMHWS.json.gz
rszMHWS.json.gz.sha256
il2cpp_dump.json.gz
il2cpp_dump.json.gz.sha256
```

## Upload

Install and log in to GitHub CLI first:

```powershell
gh auth login
```

Then run this from the repository root:

```powershell
python tools/build_data.py upload
```

Dry run without uploading:

```powershell
python tools/build_data.py upload --dry-run
```

Process only one file:

```powershell
python tools/build_data.py upload --file data/rszMHWS.json
```

## Download

GitHub Actions runs this before building:

```powershell
python tools/build_data.py download
```

For local builds, use the type schema and enum dump from the same retail game build as the original files in `data/natives/`. Skip the download if you already have matching files. The command verifies the compressed asset checksums and overwrites both local files by default.

If files are missing, first confirm that the remote `build-data` assets match the retail build. To download only the missing schema, run `python tools/build_data.py download --file data/rszMHWS.json`.

Graphics Enhancement v2.15 uses the updated retail `rszMHWS.json` (107,461,354 bytes) and the same `il2cpp_dump.json` as v2.14. The only `build-data` assets that differ between these versions are `rszMHWS.json.gz` and `rszMHWS.json.gz.sha256`.

## Notes

- `data/rszMHWS.json` and `data/il2cpp_dump.json` are ignored by Git.
- PyREUser3 0.10.3 or later reads enum definitions from `data/il2cpp_dump.json`. The build reuses those definitions for patching and verification.
- Local updates do not change the remote `build-data` release. Maintainers must upload the updated assets separately before GitHub Actions builds the mod.
- The script auto-detects the repository from `GITHUB_REPOSITORY`, `git remote.origin.url`, or `gh repo view`. Use `--repo owner/name` to override it.
