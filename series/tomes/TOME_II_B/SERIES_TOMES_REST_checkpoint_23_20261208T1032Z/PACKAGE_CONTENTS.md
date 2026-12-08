# Reading and restoring checkpoint 27

We retain the complete logical tome, including both PDFs, all TeX sources, inventory and audit histories, earlier program versions, finite controls, historical renderings and the original embedded historical containers. The tome remains INCOMPLETE. We include no previous checkpoint ZIP and no nested ZIP.

## First use

This checkpoint uses a lossless representation. Some logical files, including current PDFs and large audit tables, are reconstructed from the bundled data. They are not all ordinary directly extractable ZIP members. CHECKPOINT_27_README, the manifest and the seven current bootstrap programs are directly readable before restoration. The restored PACKAGE_CONTENTS.md contains this same guide.

We first extract the ZIP into a new directory, preserving Unix permission modes. From the extracted TOME_II_B directory, we run:

```bash
python3 -B code/checkpoint27_lossless_verify_v32_20261207.py restore-extracted . > ../checkpoint27_restore_receipt.json
```

We keep the receipt outside TOME_II_B because the restoration checks the exact file and directory census. We use a fresh extraction and retain the original ZIP. The restorer checks existing files and refuses conflicting content. After its successful completion, TOME.pdf and TOME_WITH_HIS_TEXT.pdf, the source chapters and the audit tables are ordinary files at their original paths.

## Exact preserved representation

Four physical TAR/XZ streams hold the immutable historical material, the accepted compact CP24 representation, two original CP25 PDF bases, and the fresh text/image/recipe payloads. The restorer validates their complete contents and EOFs. It reconstructs the original CP24 container as an exact logical file, and privately reconstructs the original CP25 transport used for the subsequent immutable recipes. These are two additional complete regenerated streams. Current immutable aliases and COPY/LITERAL recipes retain each logical path, byte count, SHA-256 and mode separately.

PACKAGE_MANIFEST.json records the logical paths, directories, modes, stream descriptors and exact reconstruction dependencies. Original historical containers that are logical files remain present after restoration. Only the three explicitly declared transport-only encodings are removed, and only after complete restored-tree verification. No logical work file is removed by that step.

## Runtime and evidence scope

We use Python with its standard lzma module. Exact reproduction of the original compressed containers is a hard compatibility check against the recorded native Python/liblzma identities and encoder profiles. The production environment uses /usr/bin/python3, Python3.13.5 and liblzma5.8.1. We do not assume arbitrary later encoder versions reproduce those original bytes. An incompatible environment is rejected; it does not authorize changing the preserved hashes or accepting a different container.

Ordinary restoration needs room for the entire expanded logical tree as well as temporary reconstruction. The temporary bound is computed from the manifest, with a minimum compact-phase requirement of498,733,576 bytes including reserve; this is not the total expanded-tree space requirement. Our production archive-only cold replay is a separate bounded file-by-file write, fsync, independent readback and mode check. It does not claim that a simultaneous complete clone or a cache-eviction experiment has been performed.

The restore-extracted command validates the packaged representation and exact restored census. The separate verify command compares the closed ZIP against the original frozen working tree and all three supplied-source trees; those external comparison inputs are not required merely to restore this self-contained archive. Actual production verification and cold-replay receipts are recorded after archive creation and are not represented as members of their own earlier snapshot.

## Reading the work

REPORT.md states the current mathematical status. TOME_PLAN.md and PROGRESS_LEDGER.md identify remaining obligations and actual reviews. INVENTORY.tsv and CHECK_EVENTS.tsv preserve statement bindings, inherited checks and new scoped evidence. The source-only centred-surface proposal retained in the records is pending public integration; its existence does not claim a later build, source-row promotion or Chapter4 admission.

Original supplied source trees and external paper scans are excluded from the delivered logical tree as required; their exact locators, identities and use records remain in the audits. Historical checkpoint archives themselves remain separate durable checkpoints.
