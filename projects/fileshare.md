# FileShare — project case study

[Live application](https://diufileshare.vercel.app) · [Back to profile](../README.md)

## Problem

Sharing a file or code snippet between devices should not require creating an account or keeping a permanent public upload.

## Approach

FileShare provides temporary transfers through a web interface. Recipients can use a short code, QR code or a private link. Transfers expire within 24 hours, and optional password protection is available.

## Architecture

```mermaid
flowchart LR
    A[Browser interface] --> B[Transfer API]
    B --> C[(Transfer metadata)]
    B --> D[Private object storage]
    E[Scheduled cleanup] --> C
    E --> D
    B --> F[Short-lived download links]
```

The frontend uses HTML, CSS and JavaScript. The backend uses Supabase and PostgreSQL, with Vercel hosting the frontend.

## Engineering trade-offs

- Short codes improve usability but have limited entropy; longer links and passwords offer stronger protection.
- Temporary storage reduces retention but requires reliable expiry enforcement and cleanup.
- Browser-based code editing and execution are separated from the file-transfer backend. Shared code is not executed automatically.

## Validation and limitations

The project documentation records checks for transfer creation, upload, download, revocation, password validation and expiry enforcement. These checks are not an independent security audit. Malware scanning and additional abuse prevention remain areas for improvement. This case study does not claim production-grade security or publish proprietary implementation details.

## Next steps

Improve automated regression tests, accessibility checks and performance measurements; document results with reproducible evidence.
