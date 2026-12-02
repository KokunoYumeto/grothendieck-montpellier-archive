# How the run worked: Q85_04_85_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_04_85_020

Page: cote 85, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:48 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=29
2026-12-02 08:43:51 UTC  CROP  P01 P01_c01.jpg scan_box=340,48,610,204 size=700x404
2026-12-02 08:43:51 UTC  CROP  P02 P02_c01.jpg scan_box=1146,191,1473,325 size=700x287
2026-12-02 08:43:52 UTC  CROP  P03 P03_c01.jpg scan_box=304,331,766,431 size=700x152
2026-12-02 08:43:52 UTC  CROP  P04 P04_c01.jpg scan_box=992,312,1212,407 size=700x302
2026-12-02 08:43:52 UTC  CROP  P06 P06_c01.jpg scan_box=823,454,909,551 size=621x700
2026-12-02 08:43:52 UTC  CROP  P08 P08_c01.jpg scan_box=1202,394,1424,534 size=700x441
2026-12-02 08:43:52 UTC  CROP  P09 P09_c01.jpg scan_box=422,531,1145,611 size=700x77
2026-12-02 08:43:52 UTC  CROP  P10 P10_c01.jpg scan_box=299,610,615,809 size=700x441
2026-12-02 08:43:52 UTC  CROP  P11 P11_c01.jpg scan_box=1329,589,1447,706 size=700x694
2026-12-02 08:43:53 UTC  CROP  P12 P12_c01.jpg scan_box=1457,766,1641,837 size=700x270
2026-12-02 08:43:53 UTC  CROP  P13 P13_c01.jpg scan_box=540,901,892,982 size=700x161
2026-12-02 08:43:53 UTC  CROP  P15 P15_c01.jpg scan_box=608,961,1152,1053 size=700x118
2026-12-02 08:43:53 UTC  CROP  P16 P16_c01.jpg scan_box=978,1103,1256,1228 size=700x315 on=G03
2026-12-02 08:43:53 UTC  CROP  P17 P17_c01.jpg scan_box=524,1203,830,1331 size=700x293 on=G03
2026-12-02 08:43:54 UTC  CROP  P18 P18_c01.jpg scan_box=1272,1180,1608,1295 size=700x240 on=G03
2026-12-02 08:43:54 UTC  CROP  P19 P19_c01.jpg scan_box=1367,1267,1529,1321 size=700x233
2026-12-02 08:43:54 UTC  CROP  P20 P20_c01.jpg scan_box=480,1301,847,1386 size=700x162
2026-12-02 08:43:54 UTC  CROP  P21 P21_c01.jpg scan_box=1498,1287,1584,1371 size=700x684
2026-12-02 08:43:54 UTC  CROP  P22 P22_c01.jpg scan_box=950,1348,1287,1407 size=700x123
2026-12-02 08:43:54 UTC  CROP  P24 P24_c01.jpg scan_box=721,1389,893,1452 size=700x256
2026-12-02 08:43:55 UTC  CROP  P25 P25_c01.jpg scan_box=665,1426,796,1484 size=700x310
2026-12-02 08:43:55 UTC  CROP  P26 P26_c01.jpg scan_box=671,1500,854,1586 size=700x329
2026-12-02 08:44:44 UTC  READINGS  places=24 letters=48 seen_sha256=42d2609e1a5d314040c7bea03499b16cccbdb253391daa0c111b044b79eccd35
2026-12-02 08:45:50 UTC  CROP  P01 P01_c02.jpg scan_box=497,108,697,205 size=700x340
2026-12-02 08:45:50 UTC  CROP  P02 P02_c02.jpg scan_box=982,177,1145,336 size=700x683
2026-12-02 08:45:51 UTC  CROP  P05 P05_c01.jpg scan_box=294,434,613,535 size=700x222
2026-12-02 08:45:51 UTC  CROP  P24 P24_c02.jpg scan_box=352,1386,941,1455 size=700x82
2026-12-02 08:48:07 UTC  APPLY  places=24 changed=15 page_sha256=d92a96730dc9092c47801e8614acbe8b95a5fb542fb45d26826c61e4edddab94 answers_sha256=86f1badaceb94e365006ab790c4622e7d5b8a913224d53653a6ba2a99c88d2cc unknown_commands=0
2026-12-02 08:48:07 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
