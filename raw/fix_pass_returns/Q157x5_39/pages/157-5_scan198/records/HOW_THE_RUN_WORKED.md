# How the run worked: Q157x5_39_157-5_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_39_157-5_198

Page: cote 157-5, scan 198. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:49 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=27
2026-12-03 15:43:02 UTC  CROP  P01 P01_c01.jpg scan_box=451,169,542,244 size=700x577
2026-12-03 15:43:02 UTC  CROP  P04 P04_c01.jpg scan_box=827,355,946,415 size=700x353
2026-12-03 15:43:02 UTC  CROP  P06 P06_c01.jpg scan_box=1404,471,1591,574 size=700x386
2026-12-03 15:43:02 UTC  CROP  P08 P08_c01.jpg scan_box=964,606,1298,722 size=700x243
2026-12-03 15:43:03 UTC  CROP  P11 P11_c01.jpg scan_box=826,914,946,1025 size=700x648
2026-12-03 15:43:03 UTC  CROP  P12 P12_c01.jpg scan_box=746,1023,1007,1161 size=700x370
2026-12-03 15:43:03 UTC  CROP  P15 P15_c01.jpg scan_box=541,1388,860,1489 size=700x222
2026-12-03 15:43:03 UTC  CROP  P15 P15_c02.jpg scan_box=1231,1258,1508,1372 size=700x288
2026-12-03 15:43:04 UTC  CROP  P18 P18_c01.jpg scan_box=636,1585,905,1699 size=700x297
2026-12-03 15:43:04 UTC  CROP  P25 P25_c01.jpg scan_box=1346,2034,1626,2123 size=700x222
2026-12-03 15:43:04 UTC  CROP  P26 P26_c01.jpg scan_box=818,2169,1541,2275 size=700x103
2026-12-03 15:43:04 UTC  CROP  P27 P27_c01.jpg scan_box=822,2235,1281,2322 size=700x133
2026-12-03 15:43:05 UTC  CROP  X01 X01_c01.jpg scan_box=263,659,651,771 size=700x202 on=G02
2026-12-03 15:44:02 UTC  READINGS  places=11 letters=11 seen_sha256=522ecc7a44b700fe151a036d376faba96a4500550b76fad50524432df57e2d4b
2026-12-03 15:46:20 UTC  CROP  P25 P25_c02.jpg scan_box=365,2224,535,2293 size=700x284
2026-12-03 15:46:20 UTC  CROP  X02 X02_c01.jpg scan_box=713,737,1048,836 size=700x207 on=G02
2026-12-03 15:46:21 UTC  CROP  X03 X03_c01.jpg scan_box=838,968,1605,1133 size=700x151 on=G02
2026-12-03 15:46:21 UTC  CROP  P16 P16_c01.jpg scan_box=1072,1362,1263,1451 size=700x326 on=G03
2026-12-03 15:46:22 UTC  CROP  P23 P23_c01.jpg scan_box=807,1988,1051,2079 size=700x261 on=G04
2026-12-03 15:48:18 UTC  APPLY  places=11 changed=13 page_sha256=a2a253eedb8c6625922325f0101b926c6e9b8bf5e3e255a54bbec10c6f661802 answers_sha256=ac7f313aee87306b151b9a65fdbf9a4e07aabf07a7254ec4478a1383d793882f unknown_commands=0
2026-12-03 15:48:18 UTC  DONE  all conditions hold
2026-12-03 16:06:13 UTC  DONE  all conditions hold
```
