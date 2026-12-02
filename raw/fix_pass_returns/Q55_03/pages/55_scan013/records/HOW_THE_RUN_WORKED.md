# How the run worked: Q55_03_55_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_03_55_013

Page: cote 55, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:12 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=39
2026-12-02 11:32:21 UTC  CROP  P01 P01_c01.jpg scan_box=654,114,984,184 size=700x148
2026-12-02 11:32:21 UTC  CROP  P02 P02_c01.jpg scan_box=798,183,931,247 size=700x337
2026-12-02 11:32:22 UTC  CROP  P03 P03_c01.jpg scan_box=1145,178,1311,247 size=700x291
2026-12-02 11:32:22 UTC  CROP  P04 P04_c01.jpg scan_box=287,245,407,314 size=700x402
2026-12-02 11:32:22 UTC  CROP  P05 P05_c01.jpg scan_box=1302,249,1489,314 size=700x243
2026-12-02 11:32:22 UTC  CROP  P06 P06_c01.jpg scan_box=287,320,406,376 size=700x329
2026-12-02 11:32:22 UTC  CROP  P07 P07_c01.jpg scan_box=683,387,770,446 size=700x475
2026-12-02 11:32:22 UTC  CROP  P08 P08_c01.jpg scan_box=289,450,605,526 size=700x168
2026-12-02 11:32:23 UTC  CROP  P09 P09_c01.jpg scan_box=282,517,718,578 size=700x98
2026-12-02 11:32:23 UTC  CROP  P15 P15_c01.jpg scan_box=865,710,945,778 size=700x595
2026-12-02 11:32:23 UTC  CROP  P16 P16_c01.jpg scan_box=281,783,714,841 size=700x94
2026-12-02 11:32:23 UTC  CROP  P17 P17_c01.jpg scan_box=757,788,876,840 size=700x306
2026-12-02 11:32:23 UTC  CROP  P18 P18_c01.jpg scan_box=1281,785,1418,844 size=700x301
2026-12-02 11:32:23 UTC  CROP  P19 P19_c01.jpg scan_box=798,854,1036,924 size=700x206
2026-12-02 11:32:24 UTC  CROP  P20 P20_c01.jpg scan_box=280,1190,755,1250 size=700x88
2026-12-02 11:32:24 UTC  CROP  P24 P24_c01.jpg scan_box=754,1258,880,1317 size=700x328
2026-12-02 11:32:24 UTC  CROP  P25 P25_c01.jpg scan_box=597,1324,962,1391 size=700x128
2026-12-02 11:32:24 UTC  CROP  P26 P26_c01.jpg scan_box=278,1463,739,1516 size=700x80
2026-12-02 11:32:24 UTC  CROP  P37 P37_c01.jpg scan_box=284,1800,520,1853 size=700x157
2026-12-02 11:32:24 UTC  CROP  P38 P38_c01.jpg scan_box=308,2020,402,2097 size=700x573
2026-12-02 11:32:24 UTC  CROP  P39 P39_c01.jpg scan_box=1309,1974,1679,2060 size=700x163
2026-12-02 11:33:26 UTC  READINGS  places=21 letters=42 seen_sha256=11f832e036e3bb9c31f69f4659578f69961c4a764cf1126a5434def4234cdbb9
2026-12-02 11:34:18 UTC  CROP  P08 P08_c02.jpg scan_box=1577,387,1707,449 size=700x334
2026-12-02 11:34:19 UTC  CROP  P36 P36_c01.jpg scan_box=1463,1619,1711,1741 size=700x344 on=page.jpg
2026-12-02 11:34:19 UTC  CROP  X01 X01_c01.jpg scan_box=1167,2020,1344,2082 size=700x245 on=G07
2026-12-02 11:36:00 UTC  APPLY  places=21 changed=2 page_sha256=d86873874e5b2de80b6c5892cc943f787c53ed1e2f1dea0015bc034e2316700d answers_sha256=6954eac823928ba0ae7736c359f77fd7e9a20cdf8422afd5d18b0deb3db81fe9 unknown_commands=0
2026-12-02 11:36:00 UTC  DONE  all conditions hold
2026-12-02 12:04:11 UTC  DONE  all conditions hold
```
