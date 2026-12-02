# How the run worked: Q27_04_27_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_04_27_022

Page: cote 27, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 9 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:01 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 11:45:26 UTC  CROP  P02 P02_c01.jpg scan_box=944,55,1268,199 size=700x311
2026-12-02 11:45:27 UTC  CROP  P03 P03_c01.jpg scan_box=1352,226,1537,283 size=700x216
2026-12-02 11:45:27 UTC  CROP  P04 P04_c01.jpg scan_box=453,502,698,576 size=700x211
2026-12-02 11:45:27 UTC  CROP  P05 P05_c01.jpg scan_box=949,477,1218,570 size=700x242
2026-12-02 11:45:28 UTC  CROP  P07 P07_c01.jpg scan_box=544,606,775,686 size=700x242
2026-12-02 11:45:28 UTC  CROP  P09 P09_c01.jpg scan_box=545,802,993,926 size=700x194
2026-12-02 11:45:28 UTC  CROP  P10 P10_c01.jpg scan_box=984,810,1275,909 size=700x238
2026-12-02 11:45:28 UTC  CROP  P11 P11_c01.jpg scan_box=1331,815,1455,880 size=700x367
2026-12-02 11:45:29 UTC  CROP  P12 P12_c01.jpg scan_box=340,1013,847,1124 size=700x153
2026-12-02 11:45:29 UTC  CROP  P13 P13_c01.jpg scan_box=1021,1060,1650,1157 size=700x108
2026-12-02 11:45:29 UTC  CROP  P14 P14_c01.jpg scan_box=625,1208,909,1294 size=700x212
2026-12-02 11:45:29 UTC  CROP  P14 P14_c02.jpg scan_box=1023,1191,1649,1292 size=700x113
2026-12-02 11:45:30 UTC  CROP  P16 P16_c01.jpg scan_box=353,1305,984,1480 size=700x194 on=G04
2026-12-02 11:45:30 UTC  CROP  P17 P17_c01.jpg scan_box=929,1325,1506,1604 size=700x338 on=G05
2026-12-02 11:45:30 UTC  CROP  P18 P18_c01.jpg scan_box=1135,1584,1473,1670 size=700x178
2026-12-02 11:45:30 UTC  CROP  P19 P19_c01.jpg scan_box=878,1666,1428,1748 size=700x104
2026-12-02 11:45:30 UTC  CROP  P21 P21_c01.jpg scan_box=1470,1734,1646,1822 size=700x350
2026-12-02 11:45:31 UTC  CROP  P22 P22_c01.jpg scan_box=1248,1835,1342,1898 size=700x469
2026-12-02 11:45:31 UTC  CROP  P23 P23_c01.jpg scan_box=779,2005,1515,2125 size=700x114
2026-12-02 11:47:46 UTC  CROP  P01 P01_c01.jpg scan_box=260,87,490,200 size=700x344
2026-12-02 11:47:46 UTC  CROP  P09 P09_c02.jpg scan_box=550,859,745,932 size=700x262 on=G02
2026-12-02 11:47:46 UTC  CROP  P14 P14_c03.jpg scan_box=1041,1217,1223,1271 size=700x208 on=G03
2026-12-02 11:47:46 UTC  CROP  X01 X01_c01.jpg scan_box=324,1844,532,1940 size=700x323 on=G05
2026-12-02 11:47:47 UTC  CROP  X01 X01_c02.jpg scan_box=315,2000,506,2109 size=700x399 on=G05
2026-12-02 11:47:47 UTC  CROP  P15 P15_c01.jpg scan_box=739,1270,1071,1320 size=700x105 on=G03
2026-12-02 11:49:14 UTC  READINGS  places=20 letters=38 seen_sha256=7219b9bbbe945d4d4a1558df6a32fe40de1097a54d4d38b870e9b45b09eb7bb7
2026-12-02 11:52:46 UTC  APPLY  places=20 changed=11 page_sha256=8bd9cc6348c2e973adabc3870fb758fef6ac00f2453cd7ff6e4c661c191d3ebe answers_sha256=a2f7765dfba9dcce0fa3f6e6c04189fe251b6e1653b56ef2fdc8c2f9b34a40a2 unknown_commands=1
2026-12-02 11:52:46 UTC  DONE  all conditions hold
2026-12-02 12:14:00 UTC  APPLY  places=20 changed=11 page_sha256=d37da6aa43444e17d987f7b51f1599a6f27f7be9f5e2693a87fdbdc2b95ea153 answers_sha256=b3f9d465e8e2d02ba1556d66dae71cb3650fc93aaf89787b6537387198168aab unknown_commands=1
2026-12-02 12:14:00 UTC  DONE  all conditions hold
2026-12-02 12:17:12 UTC  APPLY  places=20 changed=11 page_sha256=d37da6aa43444e17d987f7b51f1599a6f27f7be9f5e2693a87fdbdc2b95ea153 answers_sha256=f99f58d164a828bcf19a01f36bbfd169333409a16abadb919414bfbab91f0cf3 unknown_commands=1
2026-12-02 12:17:12 UTC  DONE  all conditions hold
2026-12-02 12:22:47 UTC  DONE  all conditions hold
```
