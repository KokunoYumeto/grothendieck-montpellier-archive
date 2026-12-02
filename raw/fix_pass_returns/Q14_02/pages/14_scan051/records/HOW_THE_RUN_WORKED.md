# How the run worked: Q14_02_14_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_02_14_051

Page: cote 14, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:32 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-02 12:04:37 UTC  CROP  P01 P01_c01.jpg scan_box=895,109,1190,194 size=700x202
2026-12-02 12:04:38 UTC  CROP  P01 P01_c02.jpg scan_box=187,472,442,567 size=700x261
2026-12-02 12:04:39 UTC  CROP  P01 P01_c03.jpg scan_box=1308,473,1692,572 size=700x180
2026-12-02 12:04:39 UTC  CROP  P05 P05_c01.jpg scan_box=297,1103,582,1168 size=700x160
2026-12-02 12:04:40 UTC  CROP  P08 P08_c01.jpg scan_box=1013,1253,1297,1312 size=700x145
2026-12-02 12:04:41 UTC  CROP  P14 P14_c01.jpg scan_box=988,1536,1234,1604 size=700x193
2026-12-02 12:04:41 UTC  CROP  P15 P15_c01.jpg scan_box=1997,1544,2122,1626 size=700x459
2026-12-02 12:04:42 UTC  CROP  P17 P17_c01.jpg scan_box=2011,1052,2145,1297 size=383x700
2026-12-02 12:05:18 UTC  CROP  P01 P01_c04.jpg scan_box=1250,107,1643,300 size=700x344
2026-12-02 12:05:19 UTC  CROP  P06 P06_c01.jpg scan_box=1920,1126,2011,1207 size=700x623
2026-12-02 12:05:20 UTC  CROP  P01 P01_c05.jpg scan_box=184,564,659,713 size=700x220
2026-12-02 12:06:12 UTC  READINGS  places=10 letters=20 seen_sha256=f420833c83fe7f3529cd101ff9875ab98942f4d5db4d3bcd1c296c405b0c9f3e
2026-12-02 12:07:13 UTC  CROP  P01 P01_c06.jpg scan_box=1159,488,1363,721 size=613x700
2026-12-02 12:09:41 UTC  APPLY  places=10 changed=4 page_sha256=87299a586d5f8c2cf55acb084f901717c132c69390fc521db38f5694396eeedd answers_sha256=707a4a14a897efe6e3cc64bed2a07748a674820b559feee67996577596a81d90 unknown_commands=1
2026-12-02 12:09:41 UTC  DONE  all conditions hold
2026-12-02 12:48:09 UTC  DONE  all conditions hold
```
