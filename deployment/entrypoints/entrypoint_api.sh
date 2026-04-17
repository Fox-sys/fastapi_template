#!/usr/bin/env bash
set -e

# Decode any base64-encoded secrets here before the process starts.
# Example:
#   export SOME_CERT=$(echo "$SOME_CERT_BASE64" | base64 -d)

exec python -m template.run.api
