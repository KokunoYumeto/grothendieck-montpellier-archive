# How the run worked: N34_17_34_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_17_34_187

Page: cote 34, scan 187. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:54:51 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-01 17:56:27 UTC  CROP  P01 P01_c01.jpg scan_box=1397,62,1643,139 size=700x219
2026-12-01 17:56:28 UTC  CROP  P02 P02_c01.jpg scan_box=1091,117,1652,216 size=700x124
2026-12-01 17:56:28 UTC  CROP  P07 P07_c01.jpg scan_box=242,386,475,462 size=700x228
2026-12-01 17:56:28 UTC  CROP  P11 P11_c01.jpg scan_box=981,641,1246,770 size=700x341
2026-12-01 17:56:28 UTC  CROP  P16 P16_c01.jpg scan_box=1164,910,1357,1049 size=700x504
2026-12-01 17:56:28 UTC  CROP  P17 P17_c01.jpg scan_box=1469,982,1584,1081 size=700x603
2026-12-01 17:56:29 UTC  CROP  P17 P17_c02.jpg scan_box=267,1101,846,1196 size=700x115
2026-12-01 17:56:29 UTC  CROP  P20 P20_c01.jpg scan_box=275,1292,537,1385 size=700x248
2026-12-01 17:56:29 UTC  CROP  P25 P25_c01.jpg scan_box=601,1632,758,1850 size=504x700
2026-12-01 17:56:29 UTC  CROP  P25 P25_c02.jpg scan_box=916,1611,1098,1836 size=566x700
2026-12-01 17:56:29 UTC  CROP  P26 P26_c01.jpg scan_box=685,1915,857,2003 size=700x358
2026-12-01 17:56:29 UTC  CROP  P26 P26_c02.jpg scan_box=842,1899,1102,2004 size=700x283
2026-12-01 17:56:30 UTC  CROP  P26 P26_c03.jpg scan_box=864,1998,1121,2061 size=700x172
2026-12-01 17:56:31 UTC  CROP  P27 P27_c01.jpg scan_box=277,2029,347,2105 size=645x700
2026-12-01 17:58:04 UTC  READINGS  places=11 letters=22 seen_sha256=ac1bca14913ed96082b7f9755d1800ab735c879f8f32cf893076d1851dfb6030
2026-12-01 17:58:49 UTC  CROP  P26 P26_c04.jpg scan_box=992,1905,1088,1987 size=700x598
2026-12-01 18:00:30 UTC  APPLY  places=11 changed=5 page_sha256=ab5322cda5ce247d8b3b9604f70d7fc984b496090f07b6829791d195a5911535 answers_sha256=b83e331923bc63c848859ce0806c7572ceab5861ef49fcc2fa34e7dee8bf1b89 unknown_commands=0
2026-12-01 18:00:30 UTC  DONE  all conditions hold
2026-12-01 18:09:48 UTC  DONE  all conditions hold
```
