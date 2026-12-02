# How the run worked: Q1_38_1_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_38_1_014

Page: cote 1, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:18 UTC  PLACES  places=20 pictures=8 his=6 placed_by_map=25
2026-12-02 09:11:54 UTC  CROP  P02 P02_c01.jpg scan_box=760,34,1062,117 size=700x192
2026-12-02 09:11:54 UTC  CROP  P03 P03_c01.jpg scan_box=1075,15,1724,102 size=700x94
2026-12-02 09:11:55 UTC  CROP  P06 P06_c01.jpg scan_box=253,332,641,443 size=700x200
2026-12-02 09:11:55 UTC  CROP  P08 P08_c01.jpg scan_box=624,554,1082,697 size=700x219
2026-12-02 09:11:55 UTC  CROP  P10 P10_c01.jpg scan_box=331,940,500,1000 size=700x249
2026-12-02 09:11:55 UTC  CROP  P11 P11_c01.jpg scan_box=643,955,1317,1071 size=700x120
2026-12-02 09:11:56 UTC  CROP  P12 P12_c01.jpg scan_box=1502,1164,1745,1262 size=700x282
2026-12-02 09:11:56 UTC  CROP  P13 P13_c01.jpg scan_box=461,1264,721,1339 size=700x202
2026-12-02 09:11:56 UTC  CROP  P14 P14_c01.jpg scan_box=1032,1330,1465,1415 size=700x137
2026-12-02 09:11:56 UTC  CROP  P15 P15_c01.jpg scan_box=356,1507,874,1591 size=700x114
2026-12-02 09:11:57 UTC  CROP  P18 P18_c01.jpg scan_box=1207,1841,1448,1952 size=700x322
2026-12-02 09:11:57 UTC  CROP  P19 P19_c01.jpg scan_box=896,1930,1532,2018 size=700x97
2026-12-02 09:11:57 UTC  CROP  P20 P20_c01.jpg scan_box=374,2118,792,2200 size=700x137
2026-12-02 09:11:57 UTC  CROP  P21 P21_c01.jpg scan_box=646,2181,1093,2286 size=700x164
2026-12-02 09:11:57 UTC  CROP  P22 P22_c01.jpg scan_box=649,2331,1123,2446 size=700x170
2026-12-02 09:11:58 UTC  CROP  P23 P23_c01.jpg scan_box=911,2430,982,2500 size=700x690
2026-12-02 09:11:58 UTC  CROP  P24 P24_c01.jpg scan_box=585,2491,1027,2562 size=700x112
2026-12-02 09:11:58 UTC  CROP  P25 P25_c01.jpg scan_box=1506,2504,1722,2577 size=700x237
2026-12-02 09:12:38 UTC  CROP  P03 P03_c02.jpg scan_box=1059,17,1300,70 size=700x154
2026-12-02 09:12:38 UTC  CROP  P11 P11_c02.jpg scan_box=1194,985,1324,1068 size=700x447
2026-12-02 09:12:38 UTC  CROP  P07 P07_c01.jpg scan_box=632,419,1331,505 size=700x86 on=G02
2026-12-02 09:12:38 UTC  CROP  P07 P07_c02.jpg scan_box=458,492,830,566 size=700x139 on=G03
2026-12-02 09:13:10 UTC  READINGS  places=20 letters=40 seen_sha256=716062745a65bf7f5339d738082450cc238a774511517519d92f54e82fd94da1
2026-12-02 09:14:47 UTC  CROP  X01 X01_c01.jpg scan_box=1433,301,1740,377 size=700x173 on=G02
2026-12-02 09:15:53 UTC  APPLY  places=20 changed=10 page_sha256=c799828936401ab02684b221ee7387693cb2145b5180a9b37fb59c855b20bf53 answers_sha256=24360764819bbfac0c11beba5f2fb9ba859f3dba6fc88b2a867f67236408ac28 unknown_commands=0
2026-12-02 09:15:53 UTC  DONE  all conditions hold
2026-12-02 09:35:29 UTC  DONE  all conditions hold
```
