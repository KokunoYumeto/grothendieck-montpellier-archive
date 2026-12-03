# How the run worked: Q156x8_07_156-8_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_07_156-8_038

Page: cote 156-8, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 13:30:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:19:33 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=19
2026-12-03 13:20:29 UTC  CROP  P01 P01_c01.jpg scan_box=1199,124,1377,191 size=700x263
2026-12-03 13:20:29 UTC  CROP  P02 P02_c01.jpg scan_box=1423,109,1656,193 size=700x252
2026-12-03 13:20:29 UTC  CROP  P04 P04_c01.jpg scan_box=470,239,554,291 size=700x433
2026-12-03 13:20:30 UTC  CROP  P06 P06_c01.jpg scan_box=842,220,975,278 size=700x305
2026-12-03 13:20:30 UTC  CROP  P07 P07_c01.jpg scan_box=380,303,600,389 size=700x274
2026-12-03 13:20:30 UTC  CROP  P07 P07_c02.jpg scan_box=1130,280,1317,357 size=700x288
2026-12-03 13:20:30 UTC  CROP  P08 P08_c01.jpg scan_box=1005,486,1308,617 size=700x303
2026-12-03 13:20:30 UTC  CROP  P09 P09_c01.jpg scan_box=659,676,1023,918 size=700x465
2026-12-03 13:20:30 UTC  CROP  P10 P10_c01.jpg scan_box=297,1053,738,1156 size=700x163
2026-12-03 13:20:30 UTC  CROP  P11 P11_c01.jpg scan_box=383,1185,568,1310 size=700x473
2026-12-03 13:20:31 UTC  CROP  P12 P12_c01.jpg scan_box=291,1477,406,1569 size=700x560
2026-12-03 13:20:31 UTC  CROP  P13 P13_c01.jpg scan_box=426,1591,870,1740 size=700x235
2026-12-03 13:20:31 UTC  CROP  P14 P14_c01.jpg scan_box=573,1693,1021,1792 size=700x155
2026-12-03 13:20:31 UTC  CROP  P15 P15_c01.jpg scan_box=559,1867,1033,2016 size=700x220
2026-12-03 13:20:31 UTC  CROP  P15 P15_c02.jpg scan_box=742,1943,1261,2051 size=700x146
2026-12-03 13:20:31 UTC  CROP  P15 P15_c03.jpg scan_box=1122,1852,1613,1968 size=700x165
2026-12-03 13:20:31 UTC  CROP  P16 P16_c01.jpg scan_box=597,1988,1133,2122 size=700x175
2026-12-03 13:20:32 UTC  CROP  P17 P17_c01.jpg scan_box=1321,1964,1404,2049 size=684x700
2026-12-03 13:20:32 UTC  CROP  P18 P18_c01.jpg scan_box=766,2066,905,2165 size=700x499
2026-12-03 13:20:32 UTC  CROP  P19 P19_c01.jpg scan_box=744,2148,1101,2213 size=700x127
2026-12-03 13:20:32 UTC  CROP  P19 P19_c02.jpg scan_box=757,2213,1143,2298 size=700x154
2026-12-03 13:20:32 UTC  CROP  P19 P19_c03.jpg scan_box=1204,2165,1618,2263 size=700x166
2026-12-03 13:20:32 UTC  CROP  P20 P20_c01.jpg scan_box=45,1558,330,2042 size=412x700 on=G03
2026-12-03 13:23:00 UTC  READINGS  places=18 letters=36 seen_sha256=e5abb4403f787e70be46cff6fae32742fdfa32abecc4c0708e6b8344e697a2f4
2026-12-03 13:24:01 UTC  CROP  P15 P15_c04.jpg scan_box=872,1936,1254,2049 size=700x207
2026-12-03 13:24:02 UTC  CROP  X01 X01_c01.jpg scan_box=842,1543,1616,1678 size=700x122 on=G03
2026-12-03 13:25:44 UTC  APPLY  places=18 changed=7 page_sha256=5f90513caf95b3cedf6f74fa8b89782373743f4afcb71f4df1aec14e6709abdc answers_sha256=9f1227e9bef50b02b6e96ca80150ca332a778fefeca8f3785cfa81b0992adf66 unknown_commands=0
2026-12-03 13:25:44 UTC  DONE  all conditions hold
2026-12-03 13:30:45 UTC  DONE  all conditions hold
```
