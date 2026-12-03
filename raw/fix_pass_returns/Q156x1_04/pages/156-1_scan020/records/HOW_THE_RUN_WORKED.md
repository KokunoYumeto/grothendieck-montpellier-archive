# How the run worked: Q156x1_04_156-1_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_04_156-1_020

Page: cote 156-1, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:46 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-03 15:13:35 UTC  CROP  P04 P04_c01.jpg scan_box=1021,160,1411,242 size=700x147
2026-12-03 15:13:35 UTC  CROP  P05 P05_c01.jpg scan_box=1458,167,1557,244 size=700x544
2026-12-03 15:13:35 UTC  CROP  P06 P06_c01.jpg scan_box=561,279,844,368 size=700x220
2026-12-03 15:13:35 UTC  CROP  P08 P08_c01.jpg scan_box=1044,267,1266,358 size=700x287
2026-12-03 15:13:36 UTC  CROP  P11 P11_c01.jpg scan_box=589,494,943,591 size=700x192
2026-12-03 15:13:36 UTC  CROP  P11 P11_c02.jpg scan_box=927,486,1286,588 size=700x199
2026-12-03 15:13:36 UTC  CROP  P14 P14_c01.jpg scan_box=673,1393,1064,1499 size=700x190
2026-12-03 15:13:37 UTC  CROP  P15 P15_c01.jpg scan_box=1173,1506,1530,1596 size=700x176
2026-12-03 15:13:37 UTC  CROP  P16 P16_c01.jpg scan_box=915,1600,1268,1704 size=700x206
2026-12-03 15:13:37 UTC  CROP  P17 P17_c01.jpg scan_box=596,1751,670,1813 size=700x586
2026-12-03 15:13:37 UTC  CROP  P18 P18_c01.jpg scan_box=285,1900,431,1965 size=700x312
2026-12-03 15:13:38 UTC  CROP  P19 P19_c01.jpg scan_box=1252,1794,1647,1905 size=700x197
2026-12-03 15:13:38 UTC  CROP  P21 P21_c01.jpg scan_box=303,2092,402,2182 size=700x636
2026-12-03 15:13:39 UTC  CROP  P24 P24_c01.jpg scan_box=1252,2148,1453,2235 size=700x303
2026-12-03 15:13:39 UTC  CROP  P25 P25_c01.jpg scan_box=299,2263,886,2338 size=700x89 on=G04
2026-12-03 15:14:53 UTC  CROP  P25 P25_c02.jpg scan_box=629,2259,875,2337 size=700x222 on=G04
2026-12-03 15:14:53 UTC  CROP  P25 P25_c03.jpg scan_box=435,2266,589,2337 size=700x323 on=G04
2026-12-03 15:15:19 UTC  READINGS  places=15 letters=30 seen_sha256=21f35a146ac0b614baef430ab1ef66ea692b02a0ba86cf6c0b6239aa23a32b08
2026-12-03 15:16:50 UTC  CROP  P25 P25_c04.jpg scan_box=296,2264,412,2336 size=700x434 on=G04
2026-12-03 15:17:53 UTC  APPLY  places=15 changed=2 page_sha256=b5fea20f0a615de2eef2145e05a583d4bd2e30406900c92a1f44eb7e3cda4156 answers_sha256=53add6843c99efbaee5dd33bf88d377a32dce67c285dd6edc5ecc02b69d206b5 unknown_commands=0
2026-12-03 15:17:53 UTC  DONE  all conditions hold
2026-12-03 15:26:23 UTC  DONE  all conditions hold
```
