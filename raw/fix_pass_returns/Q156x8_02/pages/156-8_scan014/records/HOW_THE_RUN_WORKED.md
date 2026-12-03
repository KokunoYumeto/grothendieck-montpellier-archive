# How the run worked: Q156x8_02_156-8_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_02_156-8_014

Page: cote 156-8, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 09:22:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:08:51 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=26
2026-12-03 09:09:52 UTC  CROP  P01 P01_c01.jpg scan_box=632,175,738,256 size=700x535
2026-12-03 09:09:52 UTC  CROP  P02 P02_c01.jpg scan_box=267,277,438,373 size=700x393
2026-12-03 09:09:52 UTC  CROP  P04 P04_c01.jpg scan_box=454,359,866,454 size=700x161
2026-12-03 09:09:53 UTC  CROP  P05 P05_c01.jpg scan_box=894,353,1067,444 size=700x368
2026-12-03 09:09:53 UTC  CROP  P07 P07_c01.jpg scan_box=288,473,518,552 size=700x240
2026-12-03 09:09:53 UTC  CROP  P08 P08_c01.jpg scan_box=597,443,673,500 size=700x525
2026-12-03 09:09:53 UTC  CROP  P09 P09_c01.jpg scan_box=656,457,948,547 size=700x216
2026-12-03 09:09:53 UTC  CROP  P10 P10_c01.jpg scan_box=1046,667,1123,741 size=700x673
2026-12-03 09:09:53 UTC  CROP  P11 P11_c01.jpg scan_box=866,754,944,813 size=700x529
2026-12-03 09:09:53 UTC  CROP  P12 P12_c01.jpg scan_box=710,834,880,899 size=700x268
2026-12-03 09:09:54 UTC  CROP  P14 P14_c01.jpg scan_box=450,970,612,1036 size=700x285
2026-12-03 09:09:54 UTC  CROP  P15 P15_c01.jpg scan_box=899,1016,1219,1079 size=700x138
2026-12-03 09:09:54 UTC  CROP  P16 P16_c01.jpg scan_box=974,1165,1229,1254 size=700x244
2026-12-03 09:09:54 UTC  CROP  P17 P17_c01.jpg scan_box=297,1308,478,1383 size=700x290
2026-12-03 09:09:54 UTC  CROP  P18 P18_c01.jpg scan_box=1483,1296,1553,1383 size=563x700
2026-12-03 09:09:54 UTC  CROP  P19 P19_c01.jpg scan_box=1367,1448,1447,1529 size=691x700
2026-12-03 09:09:54 UTC  CROP  P20 P20_c01.jpg scan_box=525,1558,760,1645 size=700x259
2026-12-03 09:09:55 UTC  CROP  P23 P23_c01.jpg scan_box=760,1858,1013,1934 size=700x210
2026-12-03 09:09:55 UTC  CROP  P24 P24_c01.jpg scan_box=1133,2026,1208,2089 size=700x588
2026-12-03 09:09:55 UTC  CROP  P25 P25_c01.jpg scan_box=1237,2017,1323,2083 size=700x537
2026-12-03 09:09:55 UTC  CROP  P26 P26_c01.jpg scan_box=699,2117,1275,2207 size=700x109
2026-12-03 09:09:55 UTC  CROP  P27 P27_c01.jpg scan_box=39,288,260,510 size=697x700
2026-12-03 09:10:40 UTC  CROP  P21 P21_c01.jpg scan_box=953,1548,1184,1608 size=700x182
2026-12-03 09:10:40 UTC  CROP  P13 P13_c01.jpg scan_box=311,924,381,971 size=700x470
2026-12-03 09:10:40 UTC  CROP  P09 P09_c02.jpg scan_box=1319,437,1395,530 size=572x700
2026-12-03 09:11:15 UTC  READINGS  places=24 letters=44 seen_sha256=9d7d6f6724beadc340c3a65d60f6bcf9d2646c7d23aacb3aa70e7a19b540c65d
2026-12-03 09:12:43 UTC  CROP  P13 P13_c02.jpg scan_box=865,828,1225,894 size=700x128
2026-12-03 09:15:52 UTC  CROP  P04 P04_c02.jpg scan_box=267,369,556,455 size=700x208
2026-12-03 09:19:00 UTC  DONE-NOT-YET  26 missing
2026-12-03 09:21:08 UTC  APPLY  places=24 changed=11 page_sha256=eac5b1ed7f478d675ddc70c38f8ebfd3ddec2d64720d8b2db42fced5b31eed38 answers_sha256=20c4335c69a54ead975e5bba3143c11f42e1dd9ca474ff7cede4e4ad3db1b152 unknown_commands=0
2026-12-03 09:21:08 UTC  DONE  all conditions hold
2026-12-03 09:22:00 UTC  APPLY  places=24 changed=11 page_sha256=b3d0c3559b21fbd9235a6308db186e1dc24e7102bb059022e9d7732fd1d54275 answers_sha256=07832df1fab0c9cde59fd471da51a4f4c0d21f28177396d370372e103081b7a8 unknown_commands=0
2026-12-03 09:22:00 UTC  DONE  all conditions hold
2026-12-03 09:22:18 UTC  DONE  all conditions hold
```
