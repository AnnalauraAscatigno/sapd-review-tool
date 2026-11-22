# SAPD review tool

Command-line tool that supports a systematic literature review (SAPD project, Group 10).
It is written in Python and does not use external services.

## Status (milestone M1)

Working now:
- import of BibTeX, RIS and CSV files into one common record format
- removal of duplicates, by DOI and by similar title

Not done yet: selection decisions, Cohen's kappa, PRISMA counts and export.

## Installation

You need Python 3.10 or newer and Git.

    git clone https://github.com/AnnalauraAscatigno/sapd-review-tool.git
    cd sapd-review-tool
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

On Linux or macOS, activate the environment with `source .venv/bin/activate`.

## Usage

Import the files exported from the databases:

    python -m reviewtool import tests/data/sample.csv tests/data/sample.ris tests/data/sample.bib

This writes `data/records.json`. Then remove the duplicates:

    python -m reviewtool dedup

This writes `data/deduplicated.json` and prints how many records were found,
how many duplicates were removed and how many records are kept.
With the three sample files the result is: 6 records, 4 duplicates removed, 2 kept.

If something is wrong (missing file, unknown format, wrong setting), the tool
stops and prints a line that starts with `Error:`.

## Settings

The file `config.json` holds the settings. For now there is one:

- `title_threshold`: a number from 0 to 1. Two titles without DOI are duplicates
  if their similarity is at least this value. The default is 0.9.

## Tests

    python -m pytest

## Docker

The `Dockerfile` uses a fixed Python version (3.13) and the fixed library
versions of `requirements.txt`, so the tool and the tests run in the same way
on any computer that has Docker. The commands below are for PowerShell.

    docker build -t sapd-review-tool .
    docker run --rm --entrypoint python sapd-review-tool -m pytest
    docker run --rm -v "${PWD}/data:/app/data" sapd-review-tool import tests/data/sample.csv tests/data/sample.ris tests/data/sample.bib
    docker run --rm -v "${PWD}/data:/app/data" sapd-review-tool dedup

On Linux or macOS, write `$(pwd)` instead of `${PWD}`.

## Folders

- `reviewtool/` - the code (record, adapters, duplicates, importer, storage, config, command line)
- `tests/` - the tests and the small sample files in `tests/data/`
- `config.json` - the settings
- `requirements.txt` - the fixed versions of the libraries
- `Dockerfile` - how to build the Docker image
- `data/` - the files produced by the tool (not saved in Git)