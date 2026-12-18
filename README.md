# Confidential archive (private)

The permanent, restricted home of material the owner classed as confidential
(2026-12-15): research, archives, internal assessments and audits. Keep this
repository private. Do not mirror it, fork it, attach it to public CI or copy
its content into public repositories, pull requests, issues, deployments or
CI artifacts.

This archive preserves the material. It does not contain the exposure: the
same content is still readable in the public source repositories (current
files, history, branches, tags and pull request refs) until the owner acts
there, and copies already taken cannot be recalled.

## Contents

| Source | Paths | Bundle | SHA-256 |
| --- | --- | --- | --- |
| ruishinor/green-core | `research/`, `research-archive/`, `docs/02-research/` | `green-core-confidential.bundle` (211 files, 43 commits, all 177 branch tips) | `908cf0abe7dbc89c2e90706ddb931aeb7ad3295e63ebd9db05e613715e970bac` |
| ruishinor/ProgressPal | `docs/audits/` | `ProgressPal-confidential.bundle` (2 files, 1 commit, 101 branch tips, 7 tags) | `2df53ac3092e097c38d74e164b18ccc3165e5c4ca018ffc7893967f9f87df5fe` |
| ruishinor/SAMVEV (research about it) | `samvev-research/rundtnorge-investigation/` | none: plain files, added 2026-12-18 | listed per file in `SHA256SUMS` |

Each bundle holds the full history of those paths only, extracted with
`git filter-repo --path` from fresh mirrors. Other files are dropped and
commit IDs differ from the source repositories. Commits reachable only
through pull request refs do not touch these paths (green-core 1,
ProgressPal 10), so the bundles are complete for them. The `snapshot-*`
folders are plain copies of the current files: green-core `main` at
`910f0b6` and ProgressPal `master` at `0e8ab4c`.

`SHA256SUMS` lists every file in this repository except itself.

`samvev-research/` holds research the owner asked to keep here rather than in Samvev's public repository. Start with `samvev-research/rundtnorge-investigation/README.md`.

## Verify and restore

```sh
sha256sum -c SHA256SUMS
git bundle verify green-core-confidential.bundle
git clone green-core-confidential.bundle green-core-research
```

## Provenance

First preserved on the private repository-governance sprint branch
`charlie/eloquent-bell-88ot2y` (`confidential-archive/`), verified on a fresh
clone, then moved here so it does not depend on a sprint pull request. That
copy stays until the owner decides to remove it.
