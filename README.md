# Document Table Shape Auditor

**GOVIND AI LABS — Govind Singh Kushwah**

Audit extracted document tables for inconsistent column counts, blank cells and non-rectangular rows.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Verification

9 actual local tests passed; the CLI example matched expected output. See TEST_REPORT.txt. GitHub CI configured, not remotely verified. Invalid inputs exit 2.

## Scope and Limitations

Fictional data only. Checks supplied cells only; does not perform OCR or infer merged cells.

## Research Context and Attribution

- [docling-project/docling](https://github.com/docling-project/docling) — previously reported license metadata: MIT; research reference only.
- [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) — previously reported license metadata: Apache-2.0; research reference only.

Independently written with AI assistance; no upstream code, models, data or assets copied or bundled. Original upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
