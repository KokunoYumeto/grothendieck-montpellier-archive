# How the run worked: Q67_09_67_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_09_67_055

Page: cote 67, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:07:41 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-02 12:08:29 UTC  CROP  P02 P02_c01.jpg scan_box=382,148,884,295 size=700x205
2026-12-02 12:08:30 UTC  CROP  P02 P02_c02.jpg scan_box=843,145,1513,285 size=700x146
2026-12-02 12:08:30 UTC  CROP  P03 P03_c01.jpg scan_box=233,329,667,404 size=700x121
2026-12-02 12:08:30 UTC  CROP  P04 P04_c01.jpg scan_box=377,413,837,528 size=700x175
2026-12-02 12:08:30 UTC  CROP  P07 P07_c01.jpg scan_box=341,581,953,688 size=700x122
2026-12-02 12:08:30 UTC  CROP  P07 P07_c02.jpg scan_box=958,572,1597,691 size=700x130
2026-12-02 12:08:30 UTC  CROP  P08 P08_c01.jpg scan_box=418,765,566,861 size=700x454
2026-12-02 12:08:30 UTC  CROP  P10 P10_c01.jpg scan_box=1450,885,1549,973 size=700x622
2026-12-02 12:08:31 UTC  CROP  P11 P11_c01.jpg scan_box=549,997,657,1090 size=700x603
2026-12-02 12:08:31 UTC  CROP  P12 P12_c01.jpg scan_box=223,1196,521,1306 size=700x258
2026-12-02 12:08:31 UTC  CROP  P14 P14_c01.jpg scan_box=819,1271,916,1383 size=606x700
2026-12-02 12:08:31 UTC  CROP  P13 P13_c01.jpg scan_box=1397,1184,1532,1288 size=700x539
2026-12-02 12:08:31 UTC  CROP  P15 P15_c01.jpg scan_box=835,1527,986,1585 size=700x269
2026-12-02 12:08:31 UTC  CROP  P16 P16_c01.jpg scan_box=1145,1481,1362,1580 size=700x319
2026-12-02 12:08:32 UTC  CROP  P17 P17_c01.jpg scan_box=1105,1726,1277,1821 size=700x387
2026-12-02 12:08:32 UTC  CROP  P18 P18_c01.jpg scan_box=918,1830,1052,1924 size=700x491
2026-12-02 12:08:32 UTC  CROP  P19 P19_c01.jpg scan_box=667,1941,954,2061 size=700x293
2026-12-02 12:08:32 UTC  CROP  P20 P20_c01.jpg scan_box=978,1953,1194,2044 size=700x295
2026-12-02 12:08:32 UTC  CROP  P21 P21_c01.jpg scan_box=430,2079,593,2173 size=700x404
2026-12-02 12:08:32 UTC  CROP  P22 P22_c01.jpg scan_box=1390,2044,1566,2128 size=700x334
2026-12-02 12:08:33 UTC  CROP  P23 P23_c01.jpg scan_box=975,2141,1368,2243 size=700x182
2026-12-02 12:09:48 UTC  READINGS  places=19 letters=36 seen_sha256=bba9ff9588bf539d7f5b1e091db0ab2bd0837e6e9de68cab848fb0cf21f6b91c
2026-12-02 12:11:20 UTC  CROP  P07 P07_c03.jpg scan_box=1444,556,1600,619 size=700x283
2026-12-02 12:13:10 UTC  APPLY  places=19 changed=9 page_sha256=3a84c0572d8f12309398e16343c975e397da43e8eba1a60929f8050dd85d0093 answers_sha256=c56eb1fb8d6b6e0cf7fa7f86118084773ddc29e6d91aca081caf044b969bda59 unknown_commands=0
2026-12-02 12:13:10 UTC  DONE  all conditions hold
2026-12-02 12:14:14 UTC  APPLY  places=19 changed=9 page_sha256=3a84c0572d8f12309398e16343c975e397da43e8eba1a60929f8050dd85d0093 answers_sha256=c56eb1fb8d6b6e0cf7fa7f86118084773ddc29e6d91aca081caf044b969bda59 unknown_commands=0
2026-12-02 12:14:14 UTC  DONE  all conditions hold
2026-12-02 12:14:42 UTC  DONE  all conditions hold
```
