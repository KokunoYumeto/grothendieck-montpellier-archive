# How the run worked: Q157x4_11_157-4_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_11_157-4_054

Page: cote 157-4, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:57 UTC.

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
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X02 (none (G02 x1.00)).

## The log

```
2026-12-03 17:07:37 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=21
2026-12-03 17:09:09 UTC  CROP  P04 P04_c01.jpg scan_box=790,272,1088,348 size=700x179
2026-12-03 17:09:09 UTC  CROP  P09 P09_c01.jpg scan_box=244,941,514,1014 size=700x189
2026-12-03 17:09:09 UTC  CROP  P11 P11_c01.jpg scan_box=227,1155,669,1239 size=700x133
2026-12-03 17:09:09 UTC  CROP  P13 P13_c01.jpg scan_box=458,1227,959,1343 size=700x162
2026-12-03 17:09:10 UTC  CROP  P18 P18_c01.jpg scan_box=932,1782,1127,1868 size=700x309
2026-12-03 17:09:10 UTC  CROP  P20 P20_c01.jpg scan_box=534,2062,900,2166 size=700x199
2026-12-03 17:09:10 UTC  CROP  P22 P22_c01.jpg scan_box=21,1025,451,1595 size=528x700 on=G03
2026-12-03 17:09:10 UTC  CROP  P22 P22_c02.jpg scan_box=15,1197,485,1858 size=498x700 on=G03
2026-12-03 17:09:10 UTC  CROP  P22 P22_c03.jpg scan_box=13,1483,466,2134 size=487x700 on=G03
2026-12-03 17:10:53 UTC  READINGS  places=7 letters=7 seen_sha256=779c7d3e8b4d37938a017af3db6ff9a5aead88f544ff4d8a9b1176b97e0a62c8
2026-12-03 17:12:45 UTC  CROP  X01 X01_c01.jpg scan_box=765,375,891,418 size=700x239 on=G01
2026-12-03 17:13:29 UTC  APPLY  places=7 changed=8 page_sha256=2e5edbd2a3eb4d40eac685e9bbcfc509fe7d67b048eddddba162cf57d8fdb6d3 answers_sha256=fdf4164ede9dc66073c03ee4ee47559cbcad46d99d13d02bc1aab56e23e2e0c6 unknown_commands=0
2026-12-03 17:13:29 UTC  DONE  all conditions hold
2026-12-03 17:20:57 UTC  DONE  all conditions hold
```
