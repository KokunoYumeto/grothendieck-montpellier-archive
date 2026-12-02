# How the run worked: Q82_08_82_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_08_82_042

Page: cote 82, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:08 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=33
2026-12-02 11:46:42 UTC  CROP  P25 P25_c01.jpg scan_box=790,1884,892,1959 size=700x515
2026-12-02 11:46:42 UTC  CROP  P28 P28_c01.jpg scan_box=1072,2174,1176,2259 size=700x572
2026-12-02 11:46:42 UTC  CROP  P31 P31_c01.jpg scan_box=850,2266,932,2332 size=700x563
2026-12-02 11:46:42 UTC  CROP  P01 P01_c01.jpg scan_box=993,63,1235,126 size=700x182
2026-12-02 11:46:43 UTC  CROP  P02 P02_c01.jpg scan_box=435,140,650,227 size=700x283
2026-12-02 11:46:43 UTC  CROP  P04 P04_c01.jpg scan_box=1105,232,1381,315 size=700x211
2026-12-02 11:46:43 UTC  CROP  P07 P07_c01.jpg scan_box=952,349,1078,433 size=700x467
2026-12-02 11:46:43 UTC  CROP  P08 P08_c01.jpg scan_box=793,293,1166,359 size=700x124
2026-12-02 11:46:44 UTC  CROP  P14 P14_c01.jpg scan_box=1057,782,1196,883 size=700x509
2026-12-02 11:46:44 UTC  CROP  P16 P16_c01.jpg scan_box=443,1048,537,1108 size=700x447
2026-12-02 11:46:44 UTC  CROP  P18 P18_c01.jpg scan_box=288,1335,718,1423 size=700x143
2026-12-02 11:46:44 UTC  CROP  P19 P19_c01.jpg scan_box=1193,1298,1260,1388 size=521x700
2026-12-02 11:46:45 UTC  CROP  P20 P20_c01.jpg scan_box=811,1407,1117,1477 size=700x160
2026-12-02 11:46:45 UTC  CROP  P21 P21_c01.jpg scan_box=1487,1413,1676,1504 size=700x337
2026-12-02 11:46:45 UTC  CROP  P23 P23_c01.jpg scan_box=1223,1455,1418,1558 size=700x370
2026-12-02 11:46:45 UTC  CROP  P24 P24_c01.jpg scan_box=552,1692,1195,1786 size=700x102
2026-12-02 11:46:45 UTC  CROP  P26 P26_c01.jpg scan_box=357,2008,600,2076 size=700x196
2026-12-02 11:46:46 UTC  CROP  P29 P29_c01.jpg scan_box=394,2269,530,2331 size=700x319
2026-12-02 11:46:46 UTC  CROP  P30 P30_c01.jpg scan_box=740,2284,788,2334 size=672x700
2026-12-02 11:46:46 UTC  CROP  P32 P32_c01.jpg scan_box=1234,2253,1411,2333 size=700x316
2026-12-02 11:46:46 UTC  CROP  P32 P32_c02.jpg scan_box=1413,2236,1637,2346 size=700x344
2026-12-02 11:46:46 UTC  CROP  P34 P34_c01.jpg scan_box=56,2241,143,2318 size=700x620 on=G05
2026-12-02 11:49:06 UTC  READINGS  places=25 letters=50 seen_sha256=cdaa63cc759f98af567e052c8285b61c4c13cfef2c25e9f086a1cf6ce5c40888
2026-12-02 11:50:27 UTC  CROP  P07 P07_c02.jpg scan_box=995,343,1143,429 size=700x407
2026-12-02 11:50:27 UTC  CROP  P08 P08_c02.jpg scan_box=1150,287,1484,357 size=700x147
2026-12-02 11:50:27 UTC  CROP  P34 P34_c02.jpg scan_box=795,279,1320,403 size=700x165 on=G01
2026-12-02 11:52:30 UTC  CROP  X01 X01_c01.jpg scan_box=291,1329,708,1415 size=700x144 on=G03
2026-12-02 11:54:55 UTC  APPLY  places=25 changed=9 page_sha256=e40c81407e4b7b143ad735c28b742fa887bd2bbf0dc6aa2b74c01d8c117958db answers_sha256=085940f25d5dfe48291fc8ce297b8c44b822993e7017cc7352ea4e3fe65c2d65 unknown_commands=0
2026-12-02 11:54:55 UTC  DONE  all conditions hold
2026-12-02 12:10:00 UTC  APPLY  places=25 changed=9 page_sha256=e40c81407e4b7b143ad735c28b742fa887bd2bbf0dc6aa2b74c01d8c117958db answers_sha256=0f85e333431570b06955b869c1710429a0edc49783a086f2c2e30bd0fb416ff5 unknown_commands=0
2026-12-02 12:10:00 UTC  DONE  all conditions hold
2026-12-02 12:10:32 UTC  DONE  all conditions hold
```
