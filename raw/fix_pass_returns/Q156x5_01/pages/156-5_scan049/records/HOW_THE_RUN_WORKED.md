# How the run worked: Q156x5_01_156-5_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5_01_156-5_049

Page: cote 156-5, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:10:18 UTC  PLACES  places=16 pictures=4 his=1 placed_by_map=19
2026-12-03 12:11:58 UTC  CROP  P01 P01_c01.jpg scan_box=621,196,912,284 size=700x212
2026-12-03 12:11:58 UTC  CROP  P02 P02_c01.jpg scan_box=855,345,1093,411 size=700x194
2026-12-03 12:11:58 UTC  CROP  P03 P03_c01.jpg scan_box=537,446,867,658 size=700x450
2026-12-03 12:11:58 UTC  CROP  P03 P03_c02.jpg scan_box=534,554,939,823 size=700x465
2026-12-03 12:11:58 UTC  CROP  P05 P05_c01.jpg scan_box=1054,473,1561,624 size=700x208
2026-12-03 12:11:58 UTC  CROP  P07 P07_c01.jpg scan_box=1548,686,1640,759 size=700x555
2026-12-03 12:11:59 UTC  CROP  P09 P09_c01.jpg scan_box=1213,745,1329,814 size=700x416 on=G02
2026-12-03 12:11:59 UTC  CROP  P10 P10_c01.jpg scan_box=1071,813,1179,886 size=700x473 on=G02
2026-12-03 12:11:59 UTC  CROP  P11 P11_c01.jpg scan_box=1071,906,1451,974 size=700x125
2026-12-03 12:11:59 UTC  CROP  P12 P12_c01.jpg scan_box=654,973,778,1051 size=700x440
2026-12-03 12:11:59 UTC  CROP  P13 P13_c01.jpg scan_box=1488,939,1629,1056 size=700x581
2026-12-03 12:11:59 UTC  CROP  P14 P14_c01.jpg scan_box=1443,1051,1510,1117 size=700x690
2026-12-03 12:11:59 UTC  CROP  P15 P15_c01.jpg scan_box=1038,1119,1128,1188 size=700x537
2026-12-03 12:12:00 UTC  CROP  P16 P16_c01.jpg scan_box=1333,1108,1441,1181 size=700x473
2026-12-03 12:12:00 UTC  CROP  P17 P17_c01.jpg scan_box=420,1263,522,1315 size=700x357
2026-12-03 12:12:00 UTC  CROP  P18 P18_c01.jpg scan_box=1257,1190,1585,1265 size=700x160
2026-12-03 12:12:00 UTC  CROP  P19 P19_c01.jpg scan_box=586,1474,1048,1576 size=700x155
2026-12-03 12:12:00 UTC  CROP  P19 P19_c02.jpg scan_box=1056,1455,1493,1577 size=700x195
2026-12-03 12:13:56 UTC  READINGS  places=16 letters=30 seen_sha256=8eb85f4066e2d5842068808e29b870f66d91a95334c790def413afa346a40559
2026-12-03 12:15:03 UTC  CROP  P05 P05_c02.jpg scan_box=1378,480,1554,542 size=700x247
2026-12-03 12:15:03 UTC  CROP  P11 P11_c02.jpg scan_box=1245,900,1515,980 size=700x207
2026-12-03 12:19:10 UTC  APPLY  places=16 changed=8 page_sha256=06312bf59949b79b75ea9bcca701c6d2ba283d6a89ba2e3948f218c5aaec2c62 answers_sha256=84fe31fec551e3391906eb4f6f3bbc3436657241499746629f69abdce4662146 unknown_commands=0
2026-12-03 12:19:10 UTC  DONE  all conditions hold
2026-12-03 12:21:30 UTC  APPLY  places=16 changed=7 page_sha256=4e546e8176a0c6b945af6bdd8bc8f591ac4a15aefe7334e84b2345570a3818dc answers_sha256=4806e68ee9609623ee1d8689ca77fee31108cf44e5c573af817001a1a09f6407 unknown_commands=0
2026-12-03 12:21:30 UTC  DONE  all conditions hold
2026-12-03 12:28:13 UTC  DONE  all conditions hold
```
