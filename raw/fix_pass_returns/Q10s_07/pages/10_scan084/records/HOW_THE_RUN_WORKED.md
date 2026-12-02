# How the run worked: Q10s_07_10_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_07_10_084

Page: cote 10, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:04 UTC  PLACES  places=14 pictures=5 his=1 placed_by_map=42
2026-12-02 15:49:56 UTC  CROP  P03 P03_c01.jpg scan_box=987,451,1088,501 size=700x347
2026-12-02 15:49:56 UTC  CROP  P05 P05_c01.jpg scan_box=789,508,866,573 size=700x591
2026-12-02 15:49:56 UTC  CROP  P09 P09_c01.jpg scan_box=383,715,467,768 size=700x442
2026-12-02 15:49:56 UTC  CROP  P10 P10_c01.jpg scan_box=754,714,825,766 size=700x513
2026-12-02 15:49:56 UTC  CROP  P11 P11_c01.jpg scan_box=545,774,749,831 size=700x196
2026-12-02 15:49:57 UTC  CROP  P22 P22_c01.jpg scan_box=894,1038,1071,1107 size=700x273
2026-12-02 15:49:57 UTC  CROP  P24 P24_c01.jpg scan_box=1400,1034,1672,1120 size=700x221
2026-12-02 15:49:57 UTC  CROP  P24 P24_c02.jpg scan_box=258,1107,627,1186 size=700x150
2026-12-02 15:49:57 UTC  CROP  P25 P25_c01.jpg scan_box=897,1112,1036,1180 size=700x342
2026-12-02 15:49:57 UTC  CROP  P28 P28_c01.jpg scan_box=646,1186,724,1238 size=700x467
2026-12-02 15:49:58 UTC  CROP  P30 P30_c01.jpg scan_box=261,1233,706,1314 size=700x127
2026-12-02 15:49:58 UTC  CROP  P32 P32_c01.jpg scan_box=988,1241,1206,1310 size=700x222
2026-12-02 15:49:58 UTC  CROP  P35 P35_c01.jpg scan_box=1053,1296,1222,1331 size=700x145
2026-12-02 15:49:58 UTC  CROP  P38 P38_c01.jpg scan_box=1029,1323,1097,1377 size=700x556
2026-12-02 15:49:58 UTC  CROP  P43 P43_c01.jpg scan_box=19,962,270,1286 size=542x700 on=page.jpg
2026-12-02 15:49:59 UTC  CROP  X01 X01_c01.jpg scan_box=464,718,587,767 size=700x279 on=G02
2026-12-02 15:51:38 UTC  READINGS  places=14 letters=16 seen_sha256=433cefb6bdbcb4dd3ba0a00267a0e574af78136fd6e387859a46760451f5a26d
2026-12-02 15:54:30 UTC  APPLY  places=14 changed=11 page_sha256=38116f8514542d9c90be89802cecb03ba863bca3e047b4e24f3e59fecf59bdba answers_sha256=047443be456acb192e9886f8494c4bf5ef386f150d7863445eedfbad753dfaa8 unknown_commands=0
2026-12-02 15:54:30 UTC  DONE  all conditions hold
```
