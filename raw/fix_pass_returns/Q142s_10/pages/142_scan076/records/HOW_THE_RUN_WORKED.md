# How the run worked: Q142s_10_142_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_10_142_076

Page: cote 142, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:05:37 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=23
2026-12-02 16:23:15 UTC  CROP  P01 P01_c01.jpg scan_box=928,155,1206,243 size=700x222
2026-12-02 16:23:16 UTC  CROP  P03 P03_c01.jpg scan_box=409,563,785,642 size=700x147
2026-12-02 16:23:16 UTC  CROP  P04 P04_c01.jpg scan_box=333,630,905,771 size=700x173
2026-12-02 16:23:16 UTC  CROP  P05 P05_c01.jpg scan_box=975,740,1321,866 size=700x255
2026-12-02 16:23:16 UTC  CROP  P12 P12_c01.jpg scan_box=1105,1151,1278,1249 size=700x397
2026-12-02 16:23:16 UTC  CROP  P13 P13_c01.jpg scan_box=286,1424,625,1544 size=700x248
2026-12-02 16:23:16 UTC  CROP  P18 P18_c01.jpg scan_box=726,1674,1072,1756 size=700x166
2026-12-02 16:23:17 UTC  CROP  P18 P18_c02.jpg scan_box=1337,1640,1621,1758 size=700x291
2026-12-02 16:23:17 UTC  CROP  P19 P19_c01.jpg scan_box=1582,1617,1666,1793 size=334x700
2026-12-02 16:23:17 UTC  CROP  P22 P22_c01.jpg scan_box=1058,1941,1204,2042 size=700x484
2026-12-02 16:23:17 UTC  CROP  P23 P23_c01.jpg scan_box=493,2178,727,2272 size=700x281
2026-12-02 16:23:17 UTC  CROP  P25 P25_c01.jpg scan_box=30,370,378,575 size=700x412
2026-12-02 16:25:06 UTC  READINGS  places=11 letters=11 seen_sha256=c302d61d65b980f5bfbb68fe5d4ea2ae7f03639467f25f6905b78252a681882a
2026-12-02 16:26:05 UTC  CROP  X01 X01_c01.jpg scan_box=1521,636,1643,684 size=700x275 on=G02
2026-12-02 16:27:45 UTC  APPLY  places=11 changed=8 page_sha256=e9a7c1870d4b9451c79ba1e92a848554cf864a02afc826ed9733a56e98fdcdd0 answers_sha256=0a7fed3b043c9c72fd5d37b3e32c2a2bcdb056b248b4b7291226a9cde0816a9a unknown_commands=0
2026-12-02 16:27:45 UTC  DONE  all conditions hold
2026-12-02 16:33:36 UTC  DONE  all conditions hold
```
