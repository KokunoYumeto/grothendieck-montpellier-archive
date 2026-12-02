# How the run worked: Q16s_01_16_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_01_16_013

Page: cote 16, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:40 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-02 15:56:49 UTC  CROP  P01 P01_c01.jpg scan_box=931,131,1187,273 size=700x388
2026-12-02 15:56:49 UTC  CROP  P03 P03_c01.jpg scan_box=735,430,1095,532 size=700x198
2026-12-02 15:56:49 UTC  CROP  P04 P04_c01.jpg scan_box=1286,693,1485,778 size=700x299
2026-12-02 15:56:50 UTC  CROP  P05 P05_c01.jpg scan_box=1015,821,1103,900 size=700x628
2026-12-02 15:56:50 UTC  CROP  P06 P06_c01.jpg scan_box=618,1187,998,1310 size=700x227
2026-12-02 15:56:50 UTC  CROP  P06 P06_c02.jpg scan_box=610,1498,1149,1735 size=700x308
2026-12-02 15:56:50 UTC  CROP  P06 P06_c03.jpg scan_box=1421,1583,1631,1674 size=700x303
2026-12-02 15:56:50 UTC  CROP  P09 P09_c01.jpg scan_box=1565,961,1665,1054 size=700x651 on=G03
2026-12-02 15:56:50 UTC  CROP  P08 P08_c01.jpg scan_box=1269,502,1656,599 size=700x175 on=G02
2026-12-02 15:57:54 UTC  READINGS  places=7 letters=10 seen_sha256=8d111a15d0c7083cfa742909b9990f50c9f4c229d71b18f3655c6e86a626d267
2026-12-02 15:59:02 UTC  CROP  P01 P01_c02.jpg scan_box=242,194,356,266 size=700x442
2026-12-02 16:00:03 UTC  APPLY  places=7 changed=2 page_sha256=98bb237a67f446f520584c3c45fc6f9d9ed704299db8f924c58623dd4df601e3 answers_sha256=30cf2cd9748e02f6270573343eb019d5f1af4dcb7fd3cab8ff5cc190cddf794d unknown_commands=0
2026-12-02 16:00:03 UTC  DONE  all conditions hold
```
