# How the run worked: P79_20_79_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_20_79_220

Page: cote 79, scan 220. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:59 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=22
2026-12-02 08:12:15 UTC  CROP  P01 P01_c01.jpg scan_box=451,76,724,158 size=700x210
2026-12-02 08:12:16 UTC  CROP  P02 P02_c01.jpg scan_box=984,24,1198,124 size=700x327
2026-12-02 08:12:16 UTC  CROP  P03 P03_c01.jpg scan_box=1235,82,1434,168 size=700x303
2026-12-02 08:12:16 UTC  CROP  P04 P04_c01.jpg scan_box=320,335,828,434 size=700x136
2026-12-02 08:12:16 UTC  CROP  P07 P07_c01.jpg scan_box=624,699,814,773 size=700x273
2026-12-02 08:12:16 UTC  CROP  P08 P08_c01.jpg scan_box=1488,677,1604,753 size=700x459
2026-12-02 08:12:16 UTC  CROP  P10 P10_c01.jpg scan_box=471,931,894,1077 size=700x242
2026-12-02 08:12:16 UTC  CROP  P10 P10_c02.jpg scan_box=497,1047,893,1146 size=700x175
2026-12-02 08:12:17 UTC  CROP  P11 P11_c01.jpg scan_box=917,1166,1521,1249 size=700x96
2026-12-02 08:12:17 UTC  CROP  P12 P12_c01.jpg scan_box=441,1230,819,1328 size=700x181
2026-12-02 08:12:17 UTC  CROP  P13 P13_c01.jpg scan_box=342,1130,886,1224 size=700x121
2026-12-02 08:12:17 UTC  CROP  P13 P13_c02.jpg scan_box=828,1179,1617,1284 size=700x93
2026-12-02 08:12:17 UTC  CROP  P14 P14_c01.jpg scan_box=565,1459,1012,1569 size=700x172
2026-12-02 08:12:17 UTC  CROP  P15 P15_c01.jpg scan_box=386,1572,1049,1681 size=700x115
2026-12-02 08:12:18 UTC  CROP  P16 P16_c01.jpg scan_box=1047,1547,1647,1673 size=700x147
2026-12-02 08:12:18 UTC  CROP  P17 P17_c01.jpg scan_box=796,1684,1109,1787 size=700x230
2026-12-02 08:12:18 UTC  CROP  P18 P18_c01.jpg scan_box=509,1770,923,1882 size=700x189
2026-12-02 08:12:18 UTC  CROP  P18 P18_c02.jpg scan_box=1063,1743,1423,1883 size=700x272
2026-12-02 08:12:18 UTC  CROP  P20 P20_c01.jpg scan_box=603,1961,1006,2062 size=700x175
2026-12-02 08:12:18 UTC  CROP  P20 P20_c02.jpg scan_box=615,2071,952,2216 size=700x301
2026-12-02 08:12:18 UTC  CROP  P20 P20_c03.jpg scan_box=1197,2137,1624,2245 size=700x177
2026-12-02 08:12:19 UTC  CROP  P21 P21_c01.jpg scan_box=557,2213,733,2283 size=700x278
2026-12-02 08:12:19 UTC  CROP  P22 P22_c01.jpg scan_box=675,2247,965,2340 size=700x224
2026-12-02 08:12:19 UTC  CROP  P23 P23_c01.jpg scan_box=26,2115,583,2303 size=700x236
2026-12-02 08:12:19 UTC  CROP  P23 P23_c02.jpg scan_box=117,2227,519,2353 size=700x219
2026-12-02 08:13:59 UTC  READINGS  places=19 letters=38 seen_sha256=561acd7e83eebb46b880cb31629de08f0fce36f8ec5222f6e2d06413f3c5afb1
2026-12-02 08:15:43 UTC  CROP  P20 P20_c04.jpg scan_box=697,2148,960,2225 size=700x205
2026-12-02 08:15:43 UTC  CROP  P13 P13_c03.jpg scan_box=877,1111,1174,1215 size=700x245 on=G03
2026-12-02 08:18:03 UTC  APPLY  places=19 changed=14 page_sha256=21af49fa08bfdab5861f61e0ec2b148a24de5c3772afb48a3fc900ecfede99c8 answers_sha256=a1b199236fb46a231cf60f30db6863dc2c8c20fe2c3027730fbe20c279af2215 unknown_commands=0
2026-12-02 08:18:03 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:18:52 UTC  CROP  X01 X01_c01.jpg scan_box=1036,1901,1212,1974 size=700x290 on=G05
2026-12-02 08:19:19 UTC  APPLY  places=19 changed=14 page_sha256=21af49fa08bfdab5861f61e0ec2b148a24de5c3772afb48a3fc900ecfede99c8 answers_sha256=a1b199236fb46a231cf60f30db6863dc2c8c20fe2c3027730fbe20c279af2215 unknown_commands=0
2026-12-02 08:19:19 UTC  DONE  all conditions hold
```
