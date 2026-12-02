# How the run worked: Q67_09_67_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_09_67_050

Page: cote 67, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:35 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=20
2026-12-02 11:30:57 UTC  CROP  P01 P01_c01.jpg scan_box=1207,278,1504,381 size=700x243
2026-12-02 11:30:58 UTC  CROP  P02 P02_c01.jpg scan_box=641,408,1000,556 size=700x289
2026-12-02 11:30:58 UTC  CROP  P04 P04_c01.jpg scan_box=445,738,648,881 size=700x493
2026-12-02 11:30:58 UTC  CROP  P08 P08_c01.jpg scan_box=340,1215,479,1292 size=700x388
2026-12-02 11:30:58 UTC  CROP  P09 P09_c01.jpg scan_box=564,1234,1222,1368 size=700x143
2026-12-02 11:30:58 UTC  CROP  P11 P11_c01.jpg scan_box=1231,1506,1433,1582 size=700x263
2026-12-02 11:30:58 UTC  CROP  P12 P12_c01.jpg scan_box=172,1662,288,1755 size=700x561
2026-12-02 11:30:59 UTC  CROP  P12 P12_c02.jpg scan_box=1168,1602,1319,1702 size=700x464
2026-12-02 11:30:59 UTC  CROP  P14 P14_c01.jpg scan_box=578,1800,1027,1928 size=700x200
2026-12-02 11:30:59 UTC  CROP  P16 P16_c01.jpg scan_box=945,1888,1057,1963 size=700x469
2026-12-02 11:30:59 UTC  CROP  P17 P17_c01.jpg scan_box=204,2018,341,2115 size=700x496
2026-12-02 11:30:59 UTC  CROP  P18 P18_c01.jpg scan_box=366,1993,559,2089 size=700x348
2026-12-02 11:32:23 UTC  READINGS  places=12 letters=23 seen_sha256=69a46232df1e75eca875c8c7bcc12ed1b5a4a1fabb95cd82d30ca357300e9917
2026-12-02 11:39:08 UTC  CROP  P16 P16_c02.jpg scan_box=1109,1877,1315,1953 size=700x258
2026-12-02 11:39:08 UTC  CROP  P09 P09_c02.jpg scan_box=572,1253,829,1336 size=700x226
2026-12-02 11:41:16 UTC  APPLY  places=12 changed=6 page_sha256=7db8e62c30aa9d295674143f7f66ee8142a154429f5437cd8f2fcb4850b304ad answers_sha256=c17e871bdca69fa6a9d9f3455003ba07f1b30aebea8a90b5db4caef097e161ca unknown_commands=0
2026-12-02 11:41:16 UTC  DONE  all conditions hold
2026-12-02 12:14:41 UTC  DONE  all conditions hold
```
