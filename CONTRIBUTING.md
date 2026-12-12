# Contributing

Corrections, broken-link reports and new resources are welcome.

## What belongs here

- Material you would recommend to someone learning the subject seriously.
- Official or author-hosted links where possible: author sites, arXiv, DOI, university pages.
- No paywalled copies of free material, and no promotional listicles.

## Adding a resource

All entries live in `tools/build.py`, in the `BOOKS`, `COURSES`, `CHANNELS`, `SITES`, `PRACTICE` and `ERAS` lists. Each entry is one line. After editing, regenerate the page and the images:

```bash
python tools/build.py     # README.md and assets/covers/
python tools/charts.py    # assets/charts/ (only if you change a chart)
```

Then open a pull request explaining why the resource should be included. The link check runs automatically on every pull request.

## Papers

Add papers to the matching era in `ERAS`, keeping the list ordered by year. Use the arXiv abstract page or the DOI as the link.
