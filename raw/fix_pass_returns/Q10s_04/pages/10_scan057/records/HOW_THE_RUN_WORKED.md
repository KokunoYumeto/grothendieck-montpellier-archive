# How the run worked: Q10s_04_10_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_04_10_057

Page: cote 10, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:55 UTC  PLACES  places=12 pictures=6 his=1 placed_by_map=47
2026-12-02 15:54:49 UTC  CROP  P01 P01_c01.jpg scan_box=333,109,749,186 size=700x130
2026-12-02 15:54:50 UTC  CROP  P02 P02_c01.jpg scan_box=1260,272,1617,346 size=700x145
2026-12-02 15:54:50 UTC  CROP  P08 P08_c01.jpg scan_box=774,558,970,630 size=700x257
2026-12-02 15:54:50 UTC  CROP  P10 P10_c01.jpg scan_box=1388,635,1508,710 size=700x438
2026-12-02 15:54:50 UTC  CROP  P35 P35_c01.jpg scan_box=635,1671,723,1734 size=700x501
2026-12-02 15:54:50 UTC  CROP  P38 P38_c01.jpg scan_box=282,1758,366,1819 size=700x508
2026-12-02 15:54:50 UTC  CROP  P40 P40_c01.jpg scan_box=238,1893,486,1970 size=700x217
2026-12-02 15:54:51 UTC  CROP  P42 P42_c01.jpg scan_box=157,1980,241,2033 size=700x442
2026-12-02 15:54:51 UTC  CROP  P43 P43_c01.jpg scan_box=533,1952,886,2027 size=700x149
2026-12-02 15:54:51 UTC  CROP  P44 P44_c01.jpg scan_box=968,1972,1226,2052 size=700x217
2026-12-02 15:54:51 UTC  CROP  P46 P46_c01.jpg scan_box=278,2047,345,2097 size=700x522
2026-12-02 15:54:51 UTC  CROP  P52 P52_c01.jpg scan_box=3,1635,143,2084 size=218x700 on=page.jpg
2026-12-02 15:55:48 UTC  CROP  P52 P52_c02.jpg scan_box=3,2039,128,2133 size=700x526 on=page.jpg
2026-12-02 15:56:38 UTC  READINGS  places=12 letters=14 seen_sha256=0d0cf291cc013c13fdadb6f637bbb9f546485390df0612acc37ec7b09758a39b
2026-12-02 15:57:20 UTC  CROP  P08 P08_c02.jpg scan_box=889,576,946,624 size=700x589
2026-12-02 15:57:20 UTC  CROP  P52 P52_c03.jpg scan_box=11,623,159,736 size=700x534 on=page.jpg
2026-12-02 15:59:02 UTC  APPLY  places=12 changed=5 page_sha256=2905e307deff328fe98912c09ee63a25a87d62fdaa35f8bb66d154289199b64a answers_sha256=60b781be17168517faf4b907c86062f9b593d88eb1bf683ac4b0d7e27a118277 unknown_commands=0
2026-12-02 15:59:02 UTC  DONE  all conditions hold
```
