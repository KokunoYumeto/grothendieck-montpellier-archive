# How the run worked: Q86_05_86_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_05_86_028

Page: cote 86, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:01 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-02 11:55:29 UTC  CROP  P01 P01_c01.jpg scan_box=556,149,898,254 size=700x215
2026-12-02 11:55:29 UTC  CROP  P01 P01_c02.jpg scan_box=985,147,1260,255 size=700x275
2026-12-02 11:55:29 UTC  CROP  P01 P01_c03.jpg scan_box=1256,144,1660,344 size=700x347
2026-12-02 11:55:29 UTC  CROP  P02 P02_c01.jpg scan_box=1284,336,1662,452 size=700x215
2026-12-02 11:55:29 UTC  CROP  P04 P04_c01.jpg scan_box=787,442,1005,512 size=700x225
2026-12-02 11:55:30 UTC  CROP  P05 P05_c01.jpg scan_box=1303,907,1510,1025 size=700x399
2026-12-02 11:55:30 UTC  CROP  P06 P06_c01.jpg scan_box=883,1174,1208,1288 size=700x246
2026-12-02 11:55:30 UTC  CROP  P08 P08_c01.jpg scan_box=520,1578,1122,1712 size=700x156
2026-12-02 11:55:30 UTC  CROP  P09 P09_c01.jpg scan_box=207,1711,1122,1873 size=700x124
2026-12-02 11:55:30 UTC  CROP  P10 P10_c01.jpg scan_box=974,1762,1332,1865 size=700x201
2026-12-02 11:55:31 UTC  CROP  P11 P11_c01.jpg scan_box=566,1996,710,2080 size=700x408
2026-12-02 11:55:31 UTC  CROP  P12 P12_c01.jpg scan_box=514,2082,1055,2218 size=700x176
2026-12-02 11:55:31 UTC  CROP  P15 P15_c01.jpg scan_box=0,2246,212,2358 size=700x370 on=page.jpg
2026-12-02 11:56:48 UTC  CROP  P15 P15_c02.jpg scan_box=1352,2038,1577,2203 size=700x513 on=G03
2026-12-02 11:57:19 UTC  READINGS  places=11 letters=21 seen_sha256=c41fe3760042da9991b8e00f6408e66b8d5bb75cf6afb24950bcfb0ae364e740
2026-12-02 11:59:35 UTC  CROP  X01 X01_c01.jpg scan_box=1121,594,1649,746 size=700x202 on=page.jpg
2026-12-02 12:01:39 UTC  APPLY  places=11 changed=7 page_sha256=f5a0208d3fc5d61165cc7200af9911c016321e0a97a87eb427985318236780d7 answers_sha256=ca609fa04fe43b533f70bb2f1cb802d7530c78c306a019cc4cba4f39db0b5526 unknown_commands=0
2026-12-02 12:01:39 UTC  DONE  all conditions hold
2026-12-02 12:23:19 UTC  DONE  all conditions hold
```
