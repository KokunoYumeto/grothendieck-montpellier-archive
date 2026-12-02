# How the run worked: Q91_14_91_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_14_91_107

Page: cote 91, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 09:41:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:57 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=27
2026-12-02 09:28:54 UTC  CROP  P02 P02_c01.jpg scan_box=544,85,1039,165 size=700x113
2026-12-02 09:28:54 UTC  CROP  P03 P03_c01.jpg scan_box=358,176,548,233 size=700x210
2026-12-02 09:28:54 UTC  CROP  P05 P05_c01.jpg scan_box=1087,185,1353,248 size=700x166
2026-12-02 09:28:54 UTC  CROP  P06 P06_c01.jpg scan_box=860,256,1069,325 size=700x231
2026-12-02 09:28:54 UTC  CROP  P07 P07_c01.jpg scan_box=280,333,562,401 size=700x169
2026-12-02 09:28:54 UTC  CROP  P09 P09_c01.jpg scan_box=336,688,410,757 size=700x653
2026-12-02 09:28:55 UTC  CROP  P11 P11_c01.jpg scan_box=326,770,584,841 size=700x193
2026-12-02 09:28:55 UTC  CROP  P13 P13_c01.jpg scan_box=354,862,500,933 size=700x340
2026-12-02 09:28:55 UTC  CROP  P15 P15_c01.jpg scan_box=350,1038,506,1106 size=700x305
2026-12-02 09:28:55 UTC  CROP  P17 P17_c01.jpg scan_box=1267,1050,1385,1109 size=700x350
2026-12-02 09:28:55 UTC  CROP  P18 P18_c01.jpg scan_box=517,1104,801,1207 size=700x254
2026-12-02 09:28:55 UTC  CROP  P19 P19_c01.jpg scan_box=820,1130,948,1210 size=700x438
2026-12-02 09:28:55 UTC  CROP  P20 P20_c01.jpg scan_box=1224,1128,1624,1229 size=700x177
2026-12-02 09:28:56 UTC  CROP  P21 P21_c01.jpg scan_box=996,1407,1180,1475 size=700x259
2026-12-02 09:28:56 UTC  CROP  P22 P22_c01.jpg scan_box=600,1454,818,1582 size=700x411
2026-12-02 09:28:56 UTC  CROP  P22 P22_c02.jpg scan_box=876,1739,1030,1820 size=700x368
2026-12-02 09:28:56 UTC  CROP  P24 P24_c01.jpg scan_box=725,1917,843,1975 size=700x344
2026-12-02 09:28:56 UTC  CROP  P25 P25_c01.jpg scan_box=1069,2001,1346,2074 size=700x184
2026-12-02 09:28:56 UTC  CROP  P27 P27_c01.jpg scan_box=1496,2018,1664,2106 size=700x367 on=page.jpg
2026-12-02 09:28:56 UTC  CROP  P28 P28_c01.jpg scan_box=15,693,453,1223 size=578x700 on=page.jpg
2026-12-02 09:30:25 UTC  READINGS  places=19 letters=38 seen_sha256=92873b5e82aab1814ed5b001fc44edc13a0a217ed2a89afabe9b217710c5bd19
2026-12-02 09:31:50 UTC  CROP  X01 X01_c01.jpg scan_box=334,1131,556,1203 size=700x227 on=G04
2026-12-02 09:33:33 UTC  APPLY  places=19 changed=12 page_sha256=e5921b6c8cc4d1842ff5b1eb0f772d63bda51677ec016e8a0736f168f83b9570 answers_sha256=7ffa4d8423c47b6e819d10a58f66c0a502f36d544e4c472ba2cd0e7e990b1287 unknown_commands=0
2026-12-02 09:33:33 UTC  DONE  all conditions hold
2026-12-02 09:41:54 UTC  DONE  all conditions hold
```
