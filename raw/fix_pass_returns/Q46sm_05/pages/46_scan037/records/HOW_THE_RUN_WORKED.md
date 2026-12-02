# How the run worked: Q46sm_05_46_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46sm_05_46_037

Page: cote 46, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PLAIN | 3 |
| SENSE | 1 |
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
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:42 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 15:42:42 UTC  CROP  P01 P01_c01.jpg scan_box=801,232,960,294 size=700x273
2026-12-02 15:42:43 UTC  CROP  P05 P05_c01.jpg scan_box=979,783,1082,848 size=700x442
2026-12-02 15:42:43 UTC  CROP  P08 P08_c01.jpg scan_box=777,1181,934,1249 size=700x303
2026-12-02 15:42:43 UTC  CROP  P09 P09_c01.jpg scan_box=1366,1181,1521,1254 size=700x330
2026-12-02 15:42:43 UTC  CROP  P10 P10_c01.jpg scan_box=739,1251,894,1315 size=700x289
2026-12-02 15:42:43 UTC  CROP  P11 P11_c01.jpg scan_box=911,1251,1023,1317 size=700x412
2026-12-02 15:42:43 UTC  CROP  P12 P12_c01.jpg scan_box=227,1328,311,1394 size=700x550
2026-12-02 15:42:44 UTC  CROP  P13 P13_c01.jpg scan_box=1414,1326,1516,1390 size=700x439
2026-12-02 15:42:44 UTC  CROP  P14 P14_c01.jpg scan_box=852,1397,1104,1463 size=700x183
2026-12-02 15:42:44 UTC  CROP  P15 P15_c01.jpg scan_box=694,1534,1135,1602 size=700x108
2026-12-02 15:42:44 UTC  CROP  P16 P16_c01.jpg scan_box=1513,1543,1655,1604 size=700x301
2026-12-02 15:42:44 UTC  CROP  P16 P16_c02.jpg scan_box=229,1612,313,1675 size=700x525
2026-12-02 15:42:44 UTC  CROP  P17 P17_c01.jpg scan_box=1480,1906,1594,1970 size=700x393
2026-12-02 15:42:45 UTC  CROP  P18 P18_c01.jpg scan_box=1154,1971,1302,2029 size=700x274
2026-12-02 15:42:45 UTC  CROP  P19 P19_c01.jpg scan_box=1308,1971,1622,2035 size=700x143
2026-12-02 15:44:13 UTC  CROP  X01 X01_c01.jpg scan_box=1040,1836,1226,1878 size=700x158 on=G05
2026-12-02 15:44:14 UTC  CROP  X02 X02_c01.jpg scan_box=964,1968,1140,2034 size=700x262 on=G05
2026-12-02 15:44:52 UTC  READINGS  places=14 letters=26 seen_sha256=1bcdf05d3123278425ffc3905f85e6ac40f9dddc16ef5aad38f340af271d2f6b
2026-12-02 15:46:37 UTC  APPLY  places=14 changed=3 page_sha256=93403ead9dc9b36cc2cdb024bb08a31b6ca08a4b4cf9e46f432bed9cf56e8287 answers_sha256=17fb04768723574400ff658828a5c940127103338d302327396628cff9d207b8 unknown_commands=0
2026-12-02 15:46:38 UTC  DONE  all conditions hold
```
