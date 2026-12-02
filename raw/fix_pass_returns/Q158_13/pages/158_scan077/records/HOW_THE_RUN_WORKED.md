# How the run worked: Q158_13_158_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_13_158_077

Page: cote 158, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:13 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=9
2026-12-02 19:36:54 UTC  CROP  P01 P01_c01.jpg scan_box=727,376,827,512 size=515x700
2026-12-02 19:36:56 UTC  CROP  P01 P01_c02.jpg scan_box=846,316,959,409 size=700x576
2026-12-02 19:36:57 UTC  CROP  P04 P04_c01.jpg scan_box=958,675,1574,864 size=700x215 on=G02
2026-12-02 19:36:57 UTC  CROP  P05 P05_c01.jpg scan_box=1054,862,1216,1022 size=700x691
2026-12-02 19:36:58 UTC  CROP  P05 P05_c02.jpg scan_box=1062,1050,1213,1205 size=682x700
2026-12-02 19:36:59 UTC  CROP  P05 P05_c03.jpg scan_box=1346,1037,1510,1183 size=700x623
2026-12-02 19:37:00 UTC  CROP  P06 P06_c01.jpg scan_box=1045,1283,1339,1403 size=700x286
2026-12-02 19:37:01 UTC  CROP  P07 P07_c01.jpg scan_box=830,1443,970,1514 size=700x355
2026-12-02 19:37:02 UTC  CROP  P08 P08_c01.jpg scan_box=537,1514,821,1650 size=700x335
2026-12-02 19:37:03 UTC  CROP  P08 P08_c02.jpg scan_box=576,1668,857,1800 size=700x329
2026-12-02 19:37:03 UTC  CROP  P09 P09_c01.jpg scan_box=625,1934,925,2253 size=658x700 on=page.jpg
2026-12-02 19:37:04 UTC  CROP  P10 P10_c01.jpg scan_box=215,155,291,239 size=633x700
2026-12-02 19:38:28 UTC  READINGS  places=8 letters=15 seen_sha256=e0d11777a2ccf673ccb590b116e65ade95b431e40e6b03e357f300f011fe66bc
2026-12-02 19:38:58 UTC  CROP  P05 P05_c04.jpg scan_box=1062,1135,1126,1190 size=700x602
2026-12-02 19:38:59 UTC  CROP  P01 P01_c03.jpg scan_box=716,180,798,288 size=531x700
2026-12-02 19:39:57 UTC  APPLY  places=8 changed=5 page_sha256=d80e8c132c3764dea40127ce189ff1ffeca6e7c15d921aaec5139afa7ea2ab33 answers_sha256=110469c3360fb266950fcd0ef625216cee2ec5fdd456a7091d6356941acbcc63 unknown_commands=0
2026-12-02 19:39:57 UTC  DONE  all conditions hold
2026-12-02 19:43:59 UTC  DONE  all conditions hold
```
