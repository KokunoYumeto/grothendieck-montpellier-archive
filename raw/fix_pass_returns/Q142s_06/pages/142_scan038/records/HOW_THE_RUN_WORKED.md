# How the run worked: Q142s_06_142_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_06_142_038

Page: cote 142, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:17 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=23
2026-12-02 15:50:39 UTC  CROP  P04 P04_c01.jpg scan_box=1115,282,1463,394 size=700x225
2026-12-02 15:50:40 UTC  CROP  P05 P05_c01.jpg scan_box=872,653,1087,788 size=700x440
2026-12-02 15:50:40 UTC  CROP  P11 P11_c01.jpg scan_box=1204,1528,1615,1679 size=700x257
2026-12-02 15:50:40 UTC  CROP  P17 P17_c01.jpg scan_box=74,1721,175,1908 size=378x700 on=G04
2026-12-02 15:50:40 UTC  CROP  P19 P19_c01.jpg scan_box=545,2036,648,2118 size=700x557
2026-12-02 15:50:40 UTC  CROP  P23 P23_c01.jpg scan_box=809,2118,959,2201 size=700x387
2026-12-02 15:50:41 UTC  CROP  P25 P25_c01.jpg scan_box=699,2184,996,2279 size=700x224
2026-12-02 15:50:41 UTC  CROP  P26 P26_c01.jpg scan_box=1058,2218,1148,2302 size=700x653
2026-12-02 15:50:41 UTC  CROP  P29 P29_c01.jpg scan_box=15,354,271,694 size=527x700 on=page.jpg
2026-12-02 15:50:41 UTC  CROP  P30 P30_c01.jpg scan_box=1327,458,1661,561 size=700x216 on=G02
2026-12-02 15:50:41 UTC  CROP  P31 P31_c01.jpg scan_box=11,1128,363,1472 size=700x684 on=page.jpg
2026-12-02 15:52:27 UTC  READINGS  places=11 letters=14 seen_sha256=5a9266dc0a63abebb141dfbc32df232aafad2d2905611f5170169b03fab941bb
2026-12-02 15:54:01 UTC  CROP  X01 X01_c01.jpg scan_box=945,1382,1045,1441 size=700x413 on=G03
2026-12-02 15:54:01 UTC  CROP  X02 X02_c01.jpg scan_box=928,1839,1063,1910 size=700x368 on=G04
2026-12-02 15:54:01 UTC  CROP  P29 P29_c02.jpg scan_box=141,302,225,376 size=700x617 on=G01
2026-12-02 15:55:11 UTC  APPLY  places=11 changed=7 page_sha256=01789547bc1561c92bd3a467527203ef9a138973c5dc8dac62ded36f3f535286 answers_sha256=7799ac09af797ac759c3fed70f1f6daba21cb3f8e6226929b12a465827e237b6 unknown_commands=0
2026-12-02 15:55:11 UTC  DONE  all conditions hold
```
