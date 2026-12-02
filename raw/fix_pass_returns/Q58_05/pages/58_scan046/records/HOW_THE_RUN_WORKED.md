# How the run worked: Q58_05_58_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_05_58_046

Page: cote 58, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 6 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:46 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=42
2026-12-02 11:26:03 UTC  CROP  P01 P01_c01.jpg scan_box=357,134,527,186 size=700x214
2026-12-02 11:26:03 UTC  CROP  P02 P02_c01.jpg scan_box=695,135,885,197 size=700x228
2026-12-02 11:26:03 UTC  CROP  P04 P04_c01.jpg scan_box=806,233,1052,294 size=700x174
2026-12-02 11:26:03 UTC  CROP  P04 P04_c02.jpg scan_box=1483,238,1618,308 size=700x363
2026-12-02 11:26:03 UTC  CROP  P12 P12_c01.jpg scan_box=1497,588,1658,666 size=700x339
2026-12-02 11:26:03 UTC  CROP  P13 P13_c01.jpg scan_box=521,682,703,745 size=700x242
2026-12-02 11:26:04 UTC  CROP  P15 P15_c01.jpg scan_box=1082,780,1371,843 size=700x153
2026-12-02 11:26:04 UTC  CROP  P17 P17_c01.jpg scan_box=377,853,553,919 size=700x262
2026-12-02 11:26:04 UTC  CROP  P18 P18_c01.jpg scan_box=1397,844,1670,924 size=700x205
2026-12-02 11:26:04 UTC  CROP  P19 P19_c01.jpg scan_box=873,923,1246,1009 size=700x161
2026-12-02 11:26:04 UTC  CROP  P20 P20_c01.jpg scan_box=1573,975,1664,1046 size=700x546 on=G02
2026-12-02 11:26:04 UTC  CROP  P21 P21_c01.jpg scan_box=1340,1035,1582,1109 size=700x214
2026-12-02 11:26:05 UTC  CROP  P22 P22_c01.jpg scan_box=1403,1094,1614,1190 size=700x318
2026-12-02 11:26:05 UTC  CROP  P23 P23_c01.jpg scan_box=1408,1182,1525,1282 size=700x598
2026-12-02 11:26:05 UTC  CROP  P24 P24_c01.jpg scan_box=1390,1288,1523,1364 size=700x400
2026-12-02 11:26:05 UTC  CROP  P25 P25_c01.jpg scan_box=949,1362,1587,1418 size=700x61
2026-12-02 11:26:05 UTC  CROP  P26 P26_c01.jpg scan_box=884,1396,1236,1487 size=700x181
2026-12-02 11:26:05 UTC  CROP  P31 P31_c01.jpg scan_box=602,1708,905,1765 size=700x132
2026-12-02 11:26:06 UTC  CROP  P34 P34_c01.jpg scan_box=1420,1714,1549,1763 size=700x266
2026-12-02 11:26:06 UTC  CROP  P36 P36_c01.jpg scan_box=450,1845,1055,1933 size=700x102
2026-12-02 11:26:06 UTC  CROP  P37 P37_c01.jpg scan_box=864,2000,1143,2066 size=700x166
2026-12-02 11:26:06 UTC  CROP  P39 P39_c01.jpg scan_box=1038,2078,1135,2135 size=700x411
2026-12-02 11:26:06 UTC  CROP  P43 P43_c01.jpg scan_box=22,817,482,1493 size=476x700
2026-12-02 11:26:06 UTC  CROP  P43 P43_c02.jpg scan_box=332,374,688,943 size=438x700
2026-12-02 11:26:07 UTC  CROP  P44 P44_c01.jpg scan_box=53,1344,440,1906 size=482x700
2026-12-02 11:26:07 UTC  CROP  P44 P44_c02.jpg scan_box=244,939,623,1486 size=485x700
2026-12-02 11:27:35 UTC  CROP  P24 P24_c02.jpg scan_box=549,1268,888,1376 size=700x223
2026-12-02 11:27:35 UTC  CROP  P43 P43_c03.jpg scan_box=527,91,883,684 size=420x700
2026-12-02 11:27:35 UTC  CROP  P44 P44_c03.jpg scan_box=0,1428,291,1940 size=398x700
2026-12-02 11:28:54 UTC  READINGS  places=30 letters=59 seen_sha256=85942e944aa3cfe02db707f18691c8a3744ba336748ca9f067d7d5fee5a764ec
2026-12-02 11:31:02 UTC  CROP  P17 P17_c02.jpg scan_box=335,847,516,926 size=700x306
2026-12-02 11:31:02 UTC  CROP  P36 P36_c02.jpg scan_box=1038,1854,1385,1918 size=700x129
2026-12-02 11:31:03 UTC  CROP  X01 X01_c01.jpg scan_box=1364,1850,1641,1936 size=700x217 on=G05
2026-12-02 11:34:49 UTC  APPLY  places=30 changed=18 page_sha256=089f37a9e0c432496fc73c092f353bbb6d385c3cf4d55ef5c0e83f923922204e answers_sha256=df554527cd3ba38ed933df03e6fb3abdbd485893ef9538059a270d02253ec035 unknown_commands=0
2026-12-02 11:34:49 UTC  DONE  all conditions hold
2026-12-02 12:01:32 UTC  APPLY  places=30 changed=18 page_sha256=089f37a9e0c432496fc73c092f353bbb6d385c3cf4d55ef5c0e83f923922204e answers_sha256=016e50875a49736e2b56bc0c4afa547c1886a633637c6953ffd69996831772a6 unknown_commands=0
2026-12-02 12:01:32 UTC  DONE  all conditions hold
2026-12-02 12:02:43 UTC  DONE  all conditions hold
```
