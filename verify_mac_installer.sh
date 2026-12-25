#!/bin/sh
# Obtain this checker separately from the official Barez repository.
# Never execute any code inside the application being checked.
set -eu
if [ "$#" -ne 1 ] || [ ! -d "$1" ] || [ -L "$1" ]; then
    echo 'Give the path to the extracted Install Barez MCP for AutoCAD.app.' >&2
    exit 64
fi
app=$(cd -P -- "$1" && pwd -P)
publisher='anchor apple generic and certificate 1[field.1.2.840.113635.100.6.2.6] exists and certificate leaf[field.1.2.840.113635.100.6.1.13] exists and certificate leaf[subject.OU] = "B8FUUD3HNM"'
if /usr/bin/codesign --verify --strict --all-architectures -R="$publisher and identifier \"local.cadbridge.installer\"" "$app" &&
   /usr/bin/codesign --verify --deep --strict --all-architectures "$app"; then
    echo 'Barez MCP for AutoCAD passed the publisher and signature checks.'
    echo 'Check the release checksum and follow all macOS safety prompts.'
else
    echo 'Verification failed. Do not run this copy.' >&2
    exit 65
fi
