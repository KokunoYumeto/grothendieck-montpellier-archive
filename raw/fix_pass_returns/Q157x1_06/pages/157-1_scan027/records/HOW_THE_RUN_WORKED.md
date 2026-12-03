# How the run worked: Q157x1_06_157-1_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_06_157-1_027

Page: cote 157-1, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 18:14:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:13 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=26
2026-12-03 18:11:08 UTC  CROP  P07 P07_c01.jpg scan_box=1331,990,1661,1099 size=700x231
2026-12-03 18:11:09 UTC  CROP  P08 P08_c01.jpg scan_box=282,1191,367,1285 size=633x700
2026-12-03 18:11:09 UTC  CROP  P08 P08_c02.jpg scan_box=552,1176,677,1246 size=700x392
2026-12-03 18:11:09 UTC  CROP  P10 P10_c01.jpg scan_box=1249,1121,1421,1185 size=700x260
2026-12-03 18:11:10 UTC  CROP  P12 P12_c01.jpg scan_box=743,1350,878,1424 size=700x384
2026-12-03 18:11:10 UTC  CROP  P13 P13_c01.jpg scan_box=1269,1399,1394,1466 size=700x375
2026-12-03 18:11:11 UTC  CROP  P18 P18_c01.jpg scan_box=419,1813,988,1888 size=700x92
2026-12-03 18:11:11 UTC  CROP  P19 P19_c01.jpg scan_box=416,1906,647,1979 size=700x221
2026-12-03 18:11:12 UTC  CROP  P20 P20_c01.jpg scan_box=970,2034,1042,2109 size=672x700
2026-12-03 18:11:12 UTC  CROP  P22 P22_c01.jpg scan_box=323,2122,495,2193 size=700x289
2026-12-03 18:11:13 UTC  CROP  P24 P24_c01.jpg scan_box=1335,2154,1478,2236 size=700x401
2026-12-03 18:11:13 UTC  CROP  P26 P26_c01.jpg scan_box=1103,2279,1276,2349 size=700x283
2026-12-03 18:12:07 UTC  READINGS  places=11 letters=11 seen_sha256=46bc0e419565cc8976cfe185f4fc3a839a5d286451c7528c7cb13098e0988c78
2026-12-03 18:14:52 UTC  APPLY  places=11 changed=7 page_sha256=94bb73b6b4668ad379cd83484dafb7644440075081006d803f3b136f873c9d87 answers_sha256=a8589914584fae08c05f7da64908fa61441c20083a2fb90187141b655f96cfa3 unknown_commands=0
2026-12-03 18:14:52 UTC  DONE  all conditions hold
```
