# Expected output (illustrative)

- Console prints the same final string as the baseline when the path is healthy.
- With `reconai` log level at DEBUG, you should see dry-run client messages (run start / result) on stderr.

This is the “one wrapper” integration point; deeper GhostLog / dashboard views come from your Recon deployment when `dry_run=False`.
