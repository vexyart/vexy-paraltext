---
this_file: RELEASING.md
---

# Releasing vexy-paraltext

Run `./test.sh` and `./build.sh package` to test and check the wheel and source archive locally. Push the release commit to the default branch, then use an authenticated GitHub CLI to start the release:

```bash
./publish.sh           # next patch
./publish.sh v1.4.0    # explicit version
```

`publish.sh` dispatches `release.yml` on the remote default branch. The workflow creates the tag if needed, checks out that tag, builds both distributions and attaches them to the GitHub release. Pushing a `vMAJOR.MINOR.PATCH` tag also starts the workflow. An existing tag selects its original commit.

## PyPI Trusted Publishing

The PyPI owner must configure a GitHub trusted publisher on the `vexy-paraltext` project with owner `vexyart`, repository `vexy-paraltext`, workflow filename `release.yml` and environment `pypi`. The workflow's `pypi` job uses GitHub OIDC and `pypa/gh-action-pypi-publish` to upload the distributions from the tagged build.

## Gated release helper

```bash
uv run --no-project --script scripts/release.py --dry-run        # test and preview in a disposable Git copy
uv run --no-project --script scripts/release.py                  # test, commit, tag, build and push
uv run --no-project --script scripts/release.py --bump minor     # or --bump major
uv run --no-project --script scripts/release.py --resume vX.Y.Z  # retry from a clean, tagged HEAD
```

Review `git status` and `git diff` before a real run. This helper includes all non-ignored working-tree changes in its release commit. It checks the attached branch against the selected remote and uses gitnextver to calculate the version. Hatch VCS derives the package version from the tag.

A dry run tests the working tree, tags a disposable copy and writes checked artifacts to `dist/preview/vX.Y.Z/`. A real run records the version, commit and SHA-256 hashes in `dist/releases/vX.Y.Z/manifest.json`, then verifies the remote branch and tag. The tag starts the GitHub build that supplies the PyPI distributions.

A live helper run requires an authenticated GitHub CLI and a remote with `release.yml`. It rejects `PUBLISH_SKIP_UPLOAD=1` before pushing, because a version tag starts publication. Use `--dry-run` for a local preview. For a retry, `--resume` verifies the saved artifacts if present. A newly pushed tag starts the workflow automatically. If the tag is already on GitHub, the helper dispatches the workflow for that tag. Check the workflow result for upload status.

## Private files and standalone clones

Corpora, TMX/PDF/EPUB inputs, databases, model weights, credentials, local configs,
agent state and generated version modules are ignored. Build inputs are explicitly
listed; the release gate rejects private filenames inside actual archives.
Public tests create synthetic fixtures in temporary directories. Never force-add
private data. Ignoring/untracking does not remove files from historical commits.

Local dependency paths belong in editable developer installs, not package metadata.
A private `.local-sources.toml` may record workstation paths; it is reference data,
not an automatically loaded uv config. Local release builds use `uv build --no-sources`.
The Python/TM tests use sibling source checkouts when present, otherwise released
packages. Release native Uubed, then Python Uubed, before either consumer.

The `Docs` workflow rebuilds `docs/` from `src_docs/` on pushes to `main`. The vendored release helpers originate in `twardoch/uubed/scripts/`.
