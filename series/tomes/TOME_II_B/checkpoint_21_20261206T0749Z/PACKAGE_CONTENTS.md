# Reading and restoring this checkpoint

The current PDFs, TeX chapters, bibliography, inventory, audit prose, programs and receipts are ordinary files in the ZIP. No previous checkpoint ZIP is included.

Historical page renderings and historical build copies are stored losslessly in `records/HISTORICAL_ASSETS.tar.xz` within the same ZIP. This keeps the complete checkpoint below the service's upload limit without discarding any previous work. `PACKAGE_MANIFEST.json` lists every original file path, byte count and SHA-256, including each member of this bundle.

To restore the historical files to their original locations after extracting the ZIP, run:

```bash
python code/restore_historical_assets.py
```

The program verifies the archive and every member, creates absent files, retains identical existing files and refuses to replace a different existing file. It accepts regular files only and rejects paths outside the unpacked tome. The historical files are supplementary evidence; current PDFs and the source needed to continue the mathematical work are already directly accessible.

The live working tree remains fully expanded. This storage change affects the packaged representation only. Attached original sources and downloaded external papers are excluded; their locators and hashes remain in the records.
