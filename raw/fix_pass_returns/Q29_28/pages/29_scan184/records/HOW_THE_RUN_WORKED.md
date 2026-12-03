# How the run worked: Q29_28_29_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_28_29_184

Page: cote 29, scan 184. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:46:48 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 14:47:13 UTC  CROP  P01 P01_c01.jpg scan_box=37,1592,129,1646 size=700x411
2026-12-03 14:47:41 UTC  READINGS  places=1 letters=2 seen_sha256=9995ca5fd8ea0607628b7140128a21978c1cf567ec4ef2a85f23f47772d29a07
2026-12-03 14:48:24 UTC  CROP  P01 P01_c02.jpg scan_box=653,542,1147,646 size=700x147 on=page.jpg
2026-12-03 14:48:24 UTC  CROP  P01 P01_c03.jpg scan_box=1123,344,1342,509 size=700x527 on=page.jpg
2026-12-03 14:50:49 UTC  APPLY  places=1 changed=1 page_sha256=fde6e5513a0c0d90493287177522f8cd20dd26c76127bdf1e18599bedd92d854 answers_sha256=20f65e6d5f545119b559a2cbfa832991ab891f11812c83a5827540785af3c7dc unknown_commands=0
2026-12-03 14:50:49 UTC  DONE  all conditions hold
```
