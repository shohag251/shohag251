# Operating systems lab — Banker's safety algorithm

An AI-assisted educational Python example for reviewing resource-allocation safety. It computes a possible safe sequence or returns None when no safe sequence exists. It does not implement the resource-request algorithm or detect an actual deadlock.

## Run locally

    python banker.py
    python -m unittest -v

Run from this directory with Python 3. No third-party packages are required.

## Complexity

Worst-case time O(n²m), space O(nm), for n processes and m resource types.

## Review status

Example and unit tests supplied; execution and student review are pending. This is a learning exercise, not a claim of independent research or authorship.
