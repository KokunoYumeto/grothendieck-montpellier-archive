# How the run worked: Q125_01_125_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_01_125_003

Page: cote 125, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:39 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=5
2026-12-02 11:33:38 UTC  CROP  P01 P01_c01.jpg scan_box=303,79,563,217 size=700x372
2026-12-02 11:33:38 UTC  CROP  P02 P02_c01.jpg scan_box=1338,175,1589,260 size=700x237
2026-12-02 11:33:38 UTC  CROP  P02 P02_c02.jpg scan_box=771,266,1073,431 size=700x382
2026-12-02 11:33:38 UTC  CROP  P03 P03_c01.jpg scan_box=1305,528,1579,653 size=700x319
2026-12-02 11:33:39 UTC  CROP  P04 P04_c01.jpg scan_box=200,1288,887,1426 size=700x141
2026-12-02 11:33:39 UTC  CROP  P04 P04_c02.jpg scan_box=1092,1346,1466,1508 size=700x303
2026-12-02 11:33:39 UTC  CROP  P04 P04_c03.jpg scan_box=1037,1611,1702,1784 size=700x182
2026-12-02 11:33:39 UTC  CROP  P04 P04_c04.jpg scan_box=1285,998,1699,1226 size=700x386
2026-12-02 11:33:39 UTC  CROP  P05 P05_c01.jpg scan_box=281,2040,555,2109 size=700x176
2026-12-02 11:33:39 UTC  CROP  P06 P06_c01.jpg scan_box=0,1538,582,2057 size=700x624
2026-12-02 11:33:40 UTC  CROP  P07 P07_c01.jpg scan_box=507,1660,976,1932 size=700x406
2026-12-02 11:34:29 UTC  CROP  P06 P06_c02.jpg scan_box=1449,1167,1707,1501 size=541x700 on=G03
2026-12-02 11:34:29 UTC  CROP  P07 P07_c02.jpg scan_box=255,1554,685,1853 size=700x487 on=page.jpg
2026-12-02 11:34:30 UTC  CROP  P04 P04_c05.jpg scan_box=1170,757,1692,971 size=700x287
2026-12-02 11:35:17 UTC  READINGS  places=7 letters=14 seen_sha256=16a3f11e1cab2bd1852a5c022e46e0db230b34ba908d51d09bebaa28d1328f44
2026-12-02 11:38:26 UTC  APPLY  places=7 changed=4 page_sha256=15dbe5a32190e658e4d44a737f3bd2df14c4e62be779f9a957272c2004ea4dd9 answers_sha256=3d3fb2606e6a28bb720e8b6463a5aa78b4f776b05fab7a06b0570e0f15c0f00d unknown_commands=2
2026-12-02 11:38:26 UTC  DONE  all conditions hold
2026-12-02 11:38:55 UTC  APPLY  places=7 changed=4 page_sha256=4577c9e26378c5bd8266841a7583b9f304fa39b366d454e76ad49e4671bf1528 answers_sha256=be5ea87660cb1a87764c152f07ea208427ffb4f111f37e0361b39d20cc7888a2 unknown_commands=1
2026-12-02 11:38:55 UTC  DONE  all conditions hold
2026-12-02 12:17:40 UTC  DONE  all conditions hold
```
