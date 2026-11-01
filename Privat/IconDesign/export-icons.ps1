$ErrorActionPreference = 'Stop'
# Install once: py -3 -m pip install Pillow
py -3 (Join-Path $PSScriptRoot 'export-icons.py')
if ($LASTEXITCODE -ne 0) { throw 'LGI icon export failed' }
