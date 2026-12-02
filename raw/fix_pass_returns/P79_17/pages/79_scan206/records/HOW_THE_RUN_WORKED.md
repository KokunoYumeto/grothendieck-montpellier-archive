# How the run worked: P79_17_79_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_17_79_206

Page: cote 79, scan 206. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:24:14 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=22
2026-12-02 08:26:05 UTC  CROP  P01 P01_c01.jpg scan_box=280,183,372,254 size=700x540
2026-12-02 08:26:05 UTC  CROP  P02 P02_c01.jpg scan_box=579,158,1018,231 size=700x116
2026-12-02 08:26:05 UTC  CROP  P06 P06_c01.jpg scan_box=524,690,914,793 size=700x185
2026-12-02 08:26:05 UTC  CROP  P06 P06_c02.jpg scan_box=952,668,1245,775 size=700x256
2026-12-02 08:26:06 UTC  CROP  P07 P07_c01.jpg scan_box=568,875,971,980 size=700x182
2026-12-02 08:26:06 UTC  CROP  P10 P10_c01.jpg scan_box=976,1009,1196,1094 size=700x270
2026-12-02 08:26:06 UTC  CROP  P11 P11_c01.jpg scan_box=1325,997,1548,1072 size=700x235
2026-12-02 08:26:06 UTC  CROP  P12 P12_c01.jpg scan_box=1350,921,1657,1022 size=700x230
2026-12-02 08:26:06 UTC  CROP  P13 P13_c01.jpg scan_box=531,1126,839,1245 size=700x270
2026-12-02 08:26:06 UTC  CROP  P13 P13_c02.jpg scan_box=909,1101,1246,1217 size=700x241
2026-12-02 08:26:06 UTC  CROP  P14 P14_c01.jpg scan_box=259,1272,607,1369 size=700x195
2026-12-02 08:26:07 UTC  CROP  P15 P15_c01.jpg scan_box=530,1355,1172,1447 size=700x100
2026-12-02 08:26:07 UTC  CROP  P15 P15_c02.jpg scan_box=880,1427,1307,1518 size=700x149
2026-12-02 08:26:07 UTC  CROP  P16 P16_c01.jpg scan_box=513,1607,1108,1758 size=700x178
2026-12-02 08:26:07 UTC  CROP  P19 P19_c01.jpg scan_box=867,1828,1318,1944 size=700x180
2026-12-02 08:26:07 UTC  CROP  P19 P19_c02.jpg scan_box=1344,1797,1658,1924 size=700x283
2026-12-02 08:26:07 UTC  CROP  P20 P20_c01.jpg scan_box=562,2029,1364,2171 size=700x124
2026-12-02 08:26:07 UTC  CROP  P22 P22_c01.jpg scan_box=541,2210,901,2359 size=700x290
2026-12-02 08:26:07 UTC  CROP  P22 P22_c02.jpg scan_box=981,2178,1596,2351 size=700x197
2026-12-02 08:26:08 UTC  CROP  P23 P23_c01.jpg scan_box=163,1963,355,2159 size=686x700
2026-12-02 08:26:08 UTC  CROP  P24 P24_c01.jpg scan_box=116,1980,309,2130 size=700x544
2026-12-02 08:26:08 UTC  CROP  P25 P25_c01.jpg scan_box=164,2246,510,2351 size=700x212 on=G05
2026-12-02 08:27:27 UTC  READINGS  places=17 letters=34 seen_sha256=b839d82ac75960970844c176bb94957f7ef1f776d7227633b2390a54a1258e7e
2026-12-02 08:28:41 UTC  CROP  P15 P15_c03.jpg scan_box=829,1359,965,1426 size=700x345
2026-12-02 08:30:10 UTC  APPLY  places=17 changed=9 page_sha256=2a5d593112610d13aa06ea253a303296142cf0968c9d040416fd23168fbd0695 answers_sha256=e0b636a15d93864e16ac72aac937e5edde68cfa01738ccb693bb5b3a4ca3e7fe unknown_commands=0
2026-12-02 08:30:10 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:30:58 UTC  CROP  P21 P21_c01.jpg scan_box=630,2180,781,2258 size=700x362 on=G05
2026-12-02 08:31:19 UTC  APPLY  places=17 changed=9 page_sha256=2a5d593112610d13aa06ea253a303296142cf0968c9d040416fd23168fbd0695 answers_sha256=e0b636a15d93864e16ac72aac937e5edde68cfa01738ccb693bb5b3a4ca3e7fe unknown_commands=0
2026-12-02 08:31:20 UTC  DONE  all conditions hold
```
