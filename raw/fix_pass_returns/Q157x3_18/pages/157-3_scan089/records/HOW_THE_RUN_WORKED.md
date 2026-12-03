# How the run worked: Q157x3_18_157-3_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_18_157-3_089

Page: cote 157-3, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:03:33 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=13
2026-12-03 17:04:08 UTC  CROP  P01 P01_c01.jpg scan_box=971,925,1135,990 size=700x277
2026-12-03 17:04:09 UTC  CROP  P02 P02_c01.jpg scan_box=205,1087,464,1188 size=700x273
2026-12-03 17:04:09 UTC  CROP  P05 P05_c01.jpg scan_box=719,1487,990,1553 size=700x170
2026-12-03 17:04:10 UTC  CROP  P06 P06_c01.jpg scan_box=237,1689,622,1789 size=700x182
2026-12-03 17:04:11 UTC  CROP  P08 P08_c01.jpg scan_box=951,1728,1190,1825 size=700x284
2026-12-03 17:04:12 UTC  CROP  P09 P09_c01.jpg scan_box=820,1848,901,1902 size=700x467
2026-12-03 17:04:12 UTC  CROP  P12 P12_c01.jpg scan_box=245,2081,507,2176 size=700x254
2026-12-03 17:04:13 UTC  CROP  P13 P13_c01.jpg scan_box=247,2163,399,2255 size=700x424
2026-12-03 17:05:04 UTC  READINGS  places=8 letters=8 seen_sha256=8c00f1cec7218c139f6ec037902ac029f08b35c877f0a169c95c2992a80b5f46
2026-12-03 17:06:32 UTC  APPLY  places=8 changed=8 page_sha256=705fe87ba794158f501447291f9dbf4db2f93fd688b550d1181edb42db719527 answers_sha256=de1b8f7940bf64c004c5cbb08f3573c977be0da81ad9e6361e3dd4c1e4d45a93 unknown_commands=0
2026-12-03 17:06:32 UTC  DONE  all conditions hold
2026-12-03 17:20:16 UTC  DONE  all conditions hold
```
