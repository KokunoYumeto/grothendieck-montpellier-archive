# How the run worked: Q64_10_64_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_10_64_118

Page: cote 64, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:35 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=14
2026-12-02 11:45:10 UTC  CROP  P01 P01_c01.jpg scan_box=507,134,1201,258 size=700x125
2026-12-02 11:45:10 UTC  CROP  P01 P01_c02.jpg scan_box=1200,126,1676,348 size=700x326
2026-12-02 11:45:10 UTC  CROP  P01 P01_c03.jpg scan_box=990,351,1676,529 size=700x182
2026-12-02 11:45:11 UTC  CROP  P02 P02_c01.jpg scan_box=1148,538,1456,653 size=700x261
2026-12-02 11:45:11 UTC  CROP  P03 P03_c01.jpg scan_box=261,638,706,746 size=700x170
2026-12-02 11:45:11 UTC  CROP  P04 P04_c01.jpg scan_box=532,701,968,784 size=700x133
2026-12-02 11:45:11 UTC  CROP  P04 P04_c02.jpg scan_box=1049,699,1269,775 size=700x242
2026-12-02 11:45:12 UTC  CROP  P05 P05_c01.jpg scan_box=587,767,1226,889 size=700x134
2026-12-02 11:45:12 UTC  CROP  P06 P06_c01.jpg scan_box=1388,917,1589,1015 size=700x341
2026-12-02 11:45:12 UTC  CROP  X01 X01_c01.jpg scan_box=233,1154,447,1271 size=700x383 on=G03
2026-12-02 11:45:13 UTC  CROP  P08 P08_c01.jpg scan_box=558,1124,757,1252 size=700x450
2026-12-02 11:45:13 UTC  CROP  P10 P10_c01.jpg scan_box=1247,1289,1663,1411 size=700x205
2026-12-02 11:45:13 UTC  CROP  P11 P11_c01.jpg scan_box=564,1640,873,1740 size=700x227
2026-12-02 11:45:13 UTC  CROP  P12 P12_c01.jpg scan_box=559,1993,902,2079 size=700x176
2026-12-02 11:45:14 UTC  CROP  P12 P12_c02.jpg scan_box=1061,2004,1518,2094 size=700x138
2026-12-02 11:45:14 UTC  CROP  P13 P13_c01.jpg scan_box=1295,2086,1382,2149 size=700x507
2026-12-02 11:45:14 UTC  CROP  P14 P14_c01.jpg scan_box=504,2233,1054,2342 size=700x139
2026-12-02 11:45:14 UTC  CROP  P14 P14_c02.jpg scan_box=1046,2208,1465,2332 size=700x207
2026-12-02 11:45:14 UTC  CROP  P15 P15_c01.jpg scan_box=16,114,514,254 size=700x197 on=G01
2026-12-02 11:45:15 UTC  CROP  P16 P16_c01.jpg scan_box=16,460,355,650 size=700x392 on=G02
2026-12-02 11:45:15 UTC  CROP  X02 X02_c01.jpg scan_box=16,2042,163,2147 size=700x500 on=G05
2026-12-02 11:45:15 UTC  CROP  P18 P18_c01.jpg scan_box=1057,2163,1307,2294 size=700x367 on=G05
2026-12-02 11:49:56 UTC  READINGS  places=15 letters=29 seen_sha256=f46ce125f428d86c5467a169190b7a0ca852767e3f46e303ff535ef805ce6175
2026-12-02 11:58:11 UTC  APPLY  places=15 changed=11 page_sha256=872b0d83de01c9df72e4369747c31c1f22e30daacb4841105c0f9f165cbec854 answers_sha256=d1601d8aa528a2373265fa619e8aa758266c767365ddd99265128e777a291297 unknown_commands=0
2026-12-02 11:58:11 UTC  DONE  all conditions hold
2026-12-02 12:09:34 UTC  DONE  all conditions hold
```
