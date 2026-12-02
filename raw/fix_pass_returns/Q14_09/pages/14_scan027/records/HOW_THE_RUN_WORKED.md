# How the run worked: Q14_09_14_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_09_14_027

Page: cote 14, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:54:38 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=24
2026-12-02 11:56:10 UTC  CROP  P02 P02_c01.jpg scan_box=1603,309,1674,386 size=645x700 on=G01
2026-12-02 11:56:10 UTC  CROP  P03 P03_c01.jpg scan_box=1059,393,1333,487 size=700x240 on=G01
2026-12-02 11:56:11 UTC  CROP  P04 P04_c01.jpg scan_box=950,503,1653,600 size=700x97 on=G01
2026-12-02 11:56:11 UTC  CROP  P06 P06_c01.jpg scan_box=1199,791,1291,874 size=700x632 on=G02
2026-12-02 11:56:11 UTC  CROP  P07 P07_c01.jpg scan_box=968,907,1314,1007 size=700x202 on=G02
2026-12-02 11:56:11 UTC  CROP  P08 P08_c01.jpg scan_box=853,1033,1083,1114 size=700x247 on=G02
2026-12-02 11:56:12 UTC  CROP  P09 P09_c01.jpg scan_box=861,1114,1193,1226 size=700x236 on=G03
2026-12-02 11:56:12 UTC  CROP  P10 P10_c01.jpg scan_box=1077,1166,1325,1269 size=700x291 on=G03
2026-12-02 11:56:12 UTC  CROP  P11 P11_c01.jpg scan_box=1047,1282,1147,1365 size=700x581 on=G03
2026-12-02 11:56:12 UTC  CROP  P12 P12_c01.jpg scan_box=1413,1296,1503,1370 size=700x576 on=G03
2026-12-02 11:56:12 UTC  CROP  P14 P14_c01.jpg scan_box=517,1555,621,1632 size=700x518 on=G03
2026-12-02 11:56:13 UTC  CROP  P15 P15_c01.jpg scan_box=1222,1497,1495,1593 size=700x246 on=G03
2026-12-02 11:56:13 UTC  CROP  P17 P17_c01.jpg scan_box=495,1717,709,1811 size=700x307 on=G04
2026-12-02 11:56:13 UTC  CROP  P18 P18_c01.jpg scan_box=712,1700,971,1809 size=700x295 on=G04
2026-12-02 11:56:13 UTC  CROP  P19 P19_c01.jpg scan_box=710,1920,1119,2036 size=700x199 on=G04
2026-12-02 11:56:14 UTC  CROP  P19 P19_c02.jpg scan_box=1047,1914,1372,2037 size=700x265 on=G04
2026-12-02 11:56:14 UTC  CROP  P20 P20_c01.jpg scan_box=1433,1943,1510,1999 size=700x509 on=G04
2026-12-02 11:56:14 UTC  CROP  P21 P21_c01.jpg scan_box=588,2018,1233,2099 size=700x88 on=G04
2026-12-02 11:56:14 UTC  CROP  P24 P24_c01.jpg scan_box=847,2085,1338,2142 size=700x81 on=G04
2026-12-02 11:56:14 UTC  CROP  P25 P25_c01.jpg scan_box=75,1563,358,1638 size=700x186 on=G04
2026-12-02 11:56:15 UTC  CROP  P26 P26_c01.jpg scan_box=70,1670,399,1899 size=700x487 on=G04
2026-12-02 11:58:30 UTC  READINGS  places=20 letters=38 seen_sha256=cefdb69c4243ba66dd42757c85ff3e6cac50b799d369a5c74a0e4408efd15499
2026-12-02 12:00:22 UTC  CROP  X01 X01_c01.jpg scan_box=956,680,1099,761 size=700x397 on=G02
2026-12-02 12:02:16 UTC  APPLY  places=20 changed=17 page_sha256=ae9063b8b5b6219de7e9ce59cdce5f7084082229c0231fc91a96066c42bc9c74 answers_sha256=fee3750886b1754e4a6bf21094391a01d049fe21a6cd17f2fad8815a0979b1f4 unknown_commands=0
2026-12-02 12:02:16 UTC  DONE  all conditions hold
2026-12-02 12:10:36 UTC  DONE  all conditions hold
```
