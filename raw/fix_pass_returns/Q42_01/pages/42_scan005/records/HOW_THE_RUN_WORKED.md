# How the run worked: Q42_01_42_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q42_01_42_005

Page: cote 42, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:30 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 11:46:48 UTC  CROP  P02 P02_c01.jpg scan_box=945,181,1103,255 size=700x328
2026-12-02 11:46:48 UTC  CROP  P03 P03_c01.jpg scan_box=1296,191,1484,294 size=700x384
2026-12-02 11:46:49 UTC  CROP  P03 P03_c02.jpg scan_box=1517,197,1639,282 size=700x488
2026-12-02 11:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=1376,295,1473,353 size=700x419
2026-12-02 11:46:49 UTC  CROP  P07 P07_c01.jpg scan_box=862,372,959,458 size=700x621
2026-12-02 11:46:49 UTC  CROP  P08 P08_c01.jpg scan_box=453,475,809,570 size=700x187
2026-12-02 11:46:50 UTC  CROP  P09 P09_c01.jpg scan_box=1185,585,1318,680 size=700x500
2026-12-02 11:46:50 UTC  CROP  P11 P11_c01.jpg scan_box=485,973,656,1084 size=700x454
2026-12-02 11:46:50 UTC  CROP  P12 P12_c01.jpg scan_box=400,1061,697,1122 size=700x144 on=G03
2026-12-02 11:46:50 UTC  CROP  P13 P13_c01.jpg scan_box=508,1108,640,1178 size=700x371
2026-12-02 11:46:51 UTC  CROP  P15 P15_c01.jpg scan_box=367,1214,559,1276 size=700x226
2026-12-02 11:46:51 UTC  CROP  P16 P16_c01.jpg scan_box=847,1207,948,1265 size=700x402
2026-12-02 11:46:51 UTC  CROP  P19 P19_c01.jpg scan_box=771,1456,996,1544 size=700x274
2026-12-02 11:46:51 UTC  CROP  P20 P20_c01.jpg scan_box=978,1427,1478,1534 size=700x150
2026-12-02 11:46:51 UTC  CROP  P22 P22_c01.jpg scan_box=1055,1615,1327,1746 size=700x337 on=G05
2026-12-02 11:46:52 UTC  CROP  P24 P24_c01.jpg scan_box=1090,1977,1631,2111 size=700x173
2026-12-02 11:46:52 UTC  CROP  P24 P24_c02.jpg scan_box=934,2091,1391,2158 size=700x103
2026-12-02 11:46:52 UTC  CROP  P27 P27_c01.jpg scan_box=26,1960,431,2144 size=700x318 on=page.jpg
2026-12-02 11:48:19 UTC  CROP  P24 P24_c03.jpg scan_box=1203,1731,1484,1820 size=700x222
2026-12-02 11:48:54 UTC  READINGS  places=17 letters=33 seen_sha256=d5d138a1ff62c37075c1cc54826c5dcca164647c6e42c324b0b8eb1ead30f717
2026-12-02 11:52:03 UTC  APPLY  places=17 changed=6 page_sha256=b5eba5514801ac291de29d9e7ddb0c78d1312bd49a8b264f2c04d9f2b13b9107 answers_sha256=093bd79e0c952dc211eb80d849fa17e9d0a72734fa50d8b345b4eec69e17fc3a unknown_commands=0
2026-12-02 11:52:03 UTC  DONE  all conditions hold
2026-12-02 12:01:46 UTC  DONE  all conditions hold
```
