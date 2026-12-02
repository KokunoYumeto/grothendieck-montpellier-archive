# How the run worked: Q135_03_135_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_03_135_017

Page: cote 135, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:12 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 11:44:18 UTC  CROP  P01 P01_c01.jpg scan_box=236,61,570,135 size=700x155
2026-12-02 11:44:18 UTC  CROP  P02 P02_c01.jpg scan_box=406,140,556,219 size=700x369
2026-12-02 11:44:19 UTC  CROP  P03 P03_c01.jpg scan_box=774,316,1505,391 size=700x72
2026-12-02 11:44:19 UTC  CROP  P04 P04_c01.jpg scan_box=444,405,510,460 size=700x583
2026-12-02 11:44:19 UTC  CROP  P06 P06_c01.jpg scan_box=1430,401,1665,477 size=700x226
2026-12-02 11:44:19 UTC  CROP  P07 P07_c01.jpg scan_box=634,494,751,557 size=700x377
2026-12-02 11:44:19 UTC  CROP  P08 P08_c01.jpg scan_box=232,551,865,628 size=700x85
2026-12-02 11:44:19 UTC  CROP  P09 P09_c01.jpg scan_box=791,598,1061,652 size=700x140
2026-12-02 11:44:20 UTC  CROP  P11 P11_c01.jpg scan_box=1323,666,1537,735 size=700x226
2026-12-02 11:44:20 UTC  CROP  P13 P13_c01.jpg scan_box=245,870,518,947 size=700x197
2026-12-02 11:44:20 UTC  CROP  P14 P14_c01.jpg scan_box=768,839,1110,938 size=700x203
2026-12-02 11:44:20 UTC  CROP  P15 P15_c01.jpg scan_box=1096,793,1327,892 size=700x300
2026-12-02 11:44:20 UTC  CROP  P17 P17_c01.jpg scan_box=719,1050,920,1126 size=700x265
2026-12-02 11:44:21 UTC  CROP  P17 P17_c02.jpg scan_box=954,1052,1074,1117 size=700x379
2026-12-02 11:44:21 UTC  CROP  P17 P17_c03.jpg scan_box=1349,1066,1482,1149 size=700x437
2026-12-02 11:44:21 UTC  CROP  P18 P18_c01.jpg scan_box=776,1158,940,1215 size=700x243
2026-12-02 11:45:33 UTC  READINGS  places=16 letters=32 seen_sha256=aaef9a3c4f60cb3888426791cf30a449fd5d5075cd4da3f2ff12e8e46cb109ec
2026-12-02 11:46:53 UTC  CROP  X01 X01_c01.jpg scan_box=612,48,694,121 size=700x623 on=G01
2026-12-02 11:46:53 UTC  CROP  X02 X02_c01.jpg scan_box=250,236,367,302 size=700x395 on=G02
2026-12-02 11:46:53 UTC  CROP  X03 X03_c01.jpg scan_box=718,230,793,297 size=700x625 on=G02
2026-12-02 11:47:57 UTC  APPLY  places=16 changed=12 page_sha256=5ec26e155963df8e142df2c9ce66d998328aa4dde1e20654157a350391f91ce3 answers_sha256=2f59ff6fd70ceff8a91ea3f6caef589cfbde38d59a318c7c3670174321d8689c unknown_commands=0
2026-12-02 11:47:57 UTC  DONE  all conditions hold
2026-12-02 12:19:43 UTC  DONE  all conditions hold
```
