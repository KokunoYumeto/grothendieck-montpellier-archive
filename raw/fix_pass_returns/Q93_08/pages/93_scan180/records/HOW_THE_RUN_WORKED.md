# How the run worked: Q93_08_93_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_08_93_180

Page: cote 93, scan 180. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:37 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 11:36:32 UTC  CROP  P01 P01_c01.jpg scan_box=356,282,661,333 size=700x117
2026-12-02 11:36:32 UTC  CROP  P04 P04_c01.jpg scan_box=582,322,1063,381 size=700x86
2026-12-02 11:36:32 UTC  CROP  P04 P04_c02.jpg scan_box=1179,300,1540,372 size=700x140
2026-12-02 11:36:33 UTC  CROP  P05 P05_c01.jpg scan_box=938,369,1066,426 size=700x312
2026-12-02 11:36:33 UTC  CROP  P06 P06_c01.jpg scan_box=288,439,575,537 size=700x239
2026-12-02 11:36:33 UTC  CROP  P07 P07_c01.jpg scan_box=573,545,788,746 size=700x654
2026-12-02 11:36:33 UTC  CROP  P07 P07_c02.jpg scan_box=801,527,1241,629 size=700x162
2026-12-02 11:36:33 UTC  CROP  P08 P08_c01.jpg scan_box=651,826,1135,937 size=700x161
2026-12-02 11:36:34 UTC  CROP  P08 P08_c02.jpg scan_box=658,921,922,1050 size=700x342
2026-12-02 11:36:34 UTC  CROP  P09 P09_c01.jpg scan_box=1072,1046,1152,1097 size=700x446
2026-12-02 11:36:34 UTC  CROP  P10 P10_c01.jpg scan_box=596,1227,1009,1326 size=700x168
2026-12-02 11:36:34 UTC  CROP  P10 P10_c02.jpg scan_box=965,1118,1414,1229 size=700x173
2026-12-02 11:36:34 UTC  CROP  P10 P10_c03.jpg scan_box=996,1202,1508,1313 size=700x152
2026-12-02 11:36:34 UTC  CROP  P11 P11_c01.jpg scan_box=572,1410,932,1529 size=700x231
2026-12-02 11:36:34 UTC  CROP  P11 P11_c02.jpg scan_box=927,1390,1287,1505 size=700x224
2026-12-02 11:36:35 UTC  CROP  P11 P11_c03.jpg scan_box=1280,1365,1642,1477 size=700x217
2026-12-02 11:36:35 UTC  CROP  P13 P13_c01.jpg scan_box=1184,1491,1280,1552 size=700x445
2026-12-02 11:36:35 UTC  CROP  P14 P14_c01.jpg scan_box=798,1684,925,1749 size=700x358 on=G04
2026-12-02 11:36:35 UTC  CROP  P15 P15_c01.jpg scan_box=511,1859,754,2038 size=700x516
2026-12-02 11:36:35 UTC  CROP  P15 P15_c02.jpg scan_box=964,1854,1234,1950 size=700x249
2026-12-02 11:36:35 UTC  CROP  P16 P16_c01.jpg scan_box=297,2023,823,2123 size=700x133 on=page.jpg
2026-12-02 11:38:13 UTC  READINGS  places=13 letters=26 seen_sha256=428c439f803066ab55b943123007e05ab57e7778a539d9742170978d28ee72c3
2026-12-02 11:39:40 UTC  CROP  P07 P07_c03.jpg scan_box=833,521,881,575 size=622x700
2026-12-02 11:39:40 UTC  CROP  P11 P11_c04.jpg scan_box=1374,1366,1448,1455 size=582x700
2026-12-02 11:41:45 UTC  APPLY  places=13 changed=4 page_sha256=3e606e9595d5faff6c084d2ac150a0899497c4d77ef11d6c4b5882eccf98b7ea answers_sha256=2f1cab0ed2187842d511c087a6025f88855023dacf66b5457f36185cd498994b unknown_commands=0
2026-12-02 11:41:45 UTC  DONE  all conditions hold
2026-12-02 12:09:30 UTC  APPLY  places=13 changed=4 page_sha256=3e606e9595d5faff6c084d2ac150a0899497c4d77ef11d6c4b5882eccf98b7ea answers_sha256=2f1cab0ed2187842d511c087a6025f88855023dacf66b5457f36185cd498994b unknown_commands=0
2026-12-02 12:09:30 UTC  DONE  all conditions hold
2026-12-02 12:11:02 UTC  DONE  all conditions hold
```
