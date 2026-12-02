# How the run worked: Q62_11_62_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_11_62_012

Page: cote 62, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:39 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=22
2026-12-02 11:33:35 UTC  CROP  P01 P01_c01.jpg scan_box=253,71,611,150 size=700x154
2026-12-02 11:33:35 UTC  CROP  P02 P02_c01.jpg scan_box=264,229,415,338 size=700x505
2026-12-02 11:33:35 UTC  CROP  P03 P03_c01.jpg scan_box=938,233,1184,312 size=700x225
2026-12-02 11:33:35 UTC  CROP  P04 P04_c01.jpg scan_box=450,335,659,442 size=700x358
2026-12-02 11:33:36 UTC  CROP  P05 P05_c01.jpg scan_box=1038,399,1259,518 size=700x377
2026-12-02 11:33:36 UTC  CROP  P06 P06_c01.jpg scan_box=756,529,1075,623 size=700x206
2026-12-02 11:33:36 UTC  CROP  P08 P08_c01.jpg scan_box=796,867,924,938 size=700x388
2026-12-02 11:33:36 UTC  CROP  P08 P08_c02.jpg scan_box=596,861,791,935 size=700x266
2026-12-02 11:33:36 UTC  CROP  P10 P10_c01.jpg scan_box=343,1057,534,1130 size=700x268
2026-12-02 11:33:36 UTC  CROP  P10 P10_c02.jpg scan_box=632,1042,827,1123 size=700x291
2026-12-02 11:33:37 UTC  CROP  P11 P11_c01.jpg scan_box=686,1143,1175,1205 size=700x89
2026-12-02 11:33:37 UTC  CROP  P12 P12_c01.jpg scan_box=875,1247,1126,1326 size=700x220
2026-12-02 11:33:37 UTC  CROP  P14 P14_c01.jpg scan_box=352,1322,617,1424 size=700x269
2026-12-02 11:33:37 UTC  CROP  P15 P15_c01.jpg scan_box=726,1331,876,1416 size=700x397
2026-12-02 11:33:37 UTC  CROP  P16 P16_c01.jpg scan_box=375,1418,712,1532 size=700x237
2026-12-02 11:33:38 UTC  CROP  P17 P17_c01.jpg scan_box=656,1434,963,1501 size=700x153
2026-12-02 11:33:38 UTC  CROP  P19 P19_c01.jpg scan_box=872,1611,1017,1698 size=700x420
2026-12-02 11:33:38 UTC  CROP  P20 P20_c01.jpg scan_box=1181,1674,1656,1807 size=700x196
2026-12-02 11:33:38 UTC  CROP  P22 P22_c01.jpg scan_box=1220,2014,1482,2094 size=700x214
2026-12-02 11:35:22 UTC  READINGS  places=21 letters=41 seen_sha256=7d2d8685169a13137bbfb24eb7fa199929edd748e0b445fb26b4cb95c2843f02
2026-12-02 11:37:30 UTC  CROP  P08 P08_c03.jpg scan_box=330,883,547,962 size=700x255
2026-12-02 11:37:30 UTC  CROP  P20 P20_c02.jpg scan_box=1101,1742,1354,1809 size=700x185
2026-12-02 11:40:49 UTC  APPLY  places=21 changed=13 page_sha256=38de4d998807a99202b2fd5c91f23153c12277c5ae856753429c4e54db9a2f76 answers_sha256=5913d4ffe7bfa77eb242a441e1db7ae537d96a23df258355f4febff4f96d3dfc unknown_commands=0
2026-12-02 11:40:49 UTC  DONE  all conditions hold
2026-12-02 12:21:30 UTC  DONE  all conditions hold
```
