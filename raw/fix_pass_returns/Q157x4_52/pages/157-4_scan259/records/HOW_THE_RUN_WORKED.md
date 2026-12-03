# How the run worked: Q157x4_52_157-4_259

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_52_157-4_259

Page: cote 157-4, scan 259. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:25 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=28
2026-12-03 14:54:23 UTC  CROP  P02 P02_c01.jpg scan_box=872,149,1058,253 size=700x391
2026-12-03 14:54:23 UTC  CROP  P04 P04_c01.jpg scan_box=228,340,726,473 size=700x187
2026-12-03 14:54:24 UTC  CROP  P07 P07_c01.jpg scan_box=1178,685,1322,765 size=700x389
2026-12-03 14:54:24 UTC  CROP  P08 P08_c01.jpg scan_box=691,791,793,857 size=700x453
2026-12-03 14:54:25 UTC  CROP  P10 P10_c01.jpg scan_box=723,1015,888,1103 size=700x373
2026-12-03 14:54:25 UTC  CROP  P11 P11_c01.jpg scan_box=775,1139,902,1270 size=679x700
2026-12-03 14:54:26 UTC  CROP  P12 P12_c01.jpg scan_box=1262,1088,1651,1200 size=700x202
2026-12-03 14:54:26 UTC  CROP  P13 P13_c01.jpg scan_box=510,1249,723,1396 size=700x483
2026-12-03 14:54:27 UTC  CROP  P17 P17_c01.jpg scan_box=973,1614,1105,1681 size=700x355 on=G05
2026-12-03 14:54:28 UTC  CROP  P18 P18_c01.jpg scan_box=1308,1563,1602,1650 size=700x207 on=G05
2026-12-03 14:54:28 UTC  CROP  P19 P19_c01.jpg scan_box=421,1794,501,1856 size=700x542 on=G05
2026-12-03 14:54:29 UTC  CROP  P21 P21_c01.jpg scan_box=871,1741,1381,1863 size=700x167 on=G05
2026-12-03 14:54:29 UTC  CROP  P26 P26_c01.jpg scan_box=1083,2150,1280,2213 size=700x224
2026-12-03 14:54:30 UTC  CROP  P27 P27_c01.jpg scan_box=455,2209,567,2297 size=700x550
2026-12-03 14:54:30 UTC  CROP  P28 P28_c01.jpg scan_box=981,2268,1178,2340 size=700x256
2026-12-03 14:55:25 UTC  CROP  P26 P26_c02.jpg scan_box=1054,2076,1501,2156 size=700x125
2026-12-03 14:56:15 UTC  READINGS  places=15 letters=15 seen_sha256=f80cbafd3506ec77215e82affe82ebd6523431a6f5032f404d04a347834d21f4
2026-12-03 14:56:55 UTC  CROP  P17 P17_c02.jpg scan_box=709,1613,1115,1725 size=700x193 on=G05
2026-12-03 14:58:35 UTC  APPLY  places=15 changed=11 page_sha256=1fc45ede0452ddf4dcec4fb488f879b62eb0bf15fa010e094f13c017af9dfc53 answers_sha256=5fb0c116cfcee45c95ff5c755c698e41e412057f1362cd5a66803d7cb4884a16 unknown_commands=0
2026-12-03 14:58:35 UTC  DONE  all conditions hold
```
