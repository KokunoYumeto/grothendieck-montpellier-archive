# How the run worked: Q90_02_90_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_02_90_018

Page: cote 90, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:37 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=25
2026-12-02 11:26:10 UTC  CROP  P01 P01_c01.jpg scan_box=334,307,565,401 size=700x285
2026-12-02 11:26:10 UTC  CROP  P02 P02_c01.jpg scan_box=294,444,437,533 size=700x436
2026-12-02 11:26:10 UTC  CROP  P04 P04_c01.jpg scan_box=311,546,760,620 size=700x115
2026-12-02 11:26:11 UTC  CROP  P06 P06_c01.jpg scan_box=325,691,414,772 size=700x637
2026-12-02 11:26:11 UTC  CROP  P07 P07_c01.jpg scan_box=474,678,723,805 size=700x357
2026-12-02 11:26:11 UTC  CROP  P08 P08_c01.jpg scan_box=954,706,1097,779 size=700x357
2026-12-02 11:26:11 UTC  CROP  P10 P10_c01.jpg scan_box=1341,703,1510,780 size=700x319
2026-12-02 11:26:11 UTC  CROP  P11 P11_c01.jpg scan_box=1011,828,1643,937 size=700x121
2026-12-02 11:26:11 UTC  CROP  P12 P12_c01.jpg scan_box=256,999,462,1056 size=700x194
2026-12-02 11:26:11 UTC  CROP  P13 P13_c01.jpg scan_box=392,1044,596,1145 size=700x347
2026-12-02 11:26:12 UTC  CROP  P15 P15_c01.jpg scan_box=267,1384,678,1479 size=700x162
2026-12-02 11:26:12 UTC  CROP  P16 P16_c01.jpg scan_box=1056,1450,1273,1528 size=700x252
2026-12-02 11:26:12 UTC  CROP  P17 P17_c01.jpg scan_box=1160,1455,1275,1525 size=700x426
2026-12-02 11:26:12 UTC  CROP  P18 P18_c01.jpg scan_box=1476,1522,1590,1611 size=700x546
2026-12-02 11:26:12 UTC  CROP  P19 P19_c01.jpg scan_box=279,1644,377,1706 size=700x443
2026-12-02 11:26:12 UTC  CROP  P22 P22_c01.jpg scan_box=1320,1613,1526,1698 size=700x289
2026-12-02 11:26:13 UTC  CROP  P23 P23_c01.jpg scan_box=420,1724,770,1809 size=700x170
2026-12-02 11:26:13 UTC  CROP  P24 P24_c01.jpg scan_box=890,1845,1097,1902 size=700x193
2026-12-02 11:26:13 UTC  CROP  P25 P25_c01.jpg scan_box=527,1899,1202,1974 size=700x78
2026-12-02 11:27:42 UTC  READINGS  places=19 letters=38 seen_sha256=33c11988d55938bd493d0c600c84bed54e7f599ed5d2ce921a03597a38ab36c8
2026-12-02 11:30:28 UTC  APPLY  places=19 changed=7 page_sha256=419420e3d55c34778e14f8294c537c5a976df35d4c2955eec964601954b5fec0 answers_sha256=e8d417f694525800407cae6821739d7a60a57ed29eadd68a2299322410be1db6 unknown_commands=0
2026-12-02 11:30:28 UTC  DONE  all conditions hold
2026-12-02 12:06:00 UTC  APPLY  places=19 changed=7 page_sha256=419420e3d55c34778e14f8294c537c5a976df35d4c2955eec964601954b5fec0 answers_sha256=53b77f68c430faf48703629c97d0aa7b9140506864d3d77c8d30a54cb2452e41 unknown_commands=0
2026-12-02 12:06:00 UTC  DONE  all conditions hold
2026-12-02 12:06:53 UTC  DONE  all conditions hold
```
