# How the run worked: Q93_12_93_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_12_93_204

Page: cote 93, scan 204. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:00 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=18
2026-12-02 08:57:53 UTC  CROP  P01 P01_c01.jpg scan_box=277,80,361,137 size=700x475
2026-12-02 08:57:53 UTC  CROP  P02 P02_c01.jpg scan_box=782,83,924,144 size=700x301
2026-12-02 08:57:53 UTC  CROP  P03 P03_c01.jpg scan_box=1293,79,1551,150 size=700x193
2026-12-02 08:57:53 UTC  CROP  P04 P04_c01.jpg scan_box=728,156,937,224 size=700x228
2026-12-02 08:57:53 UTC  CROP  P05 P05_c01.jpg scan_box=1235,156,1334,240 size=700x594
2026-12-02 08:57:54 UTC  CROP  P06 P06_c01.jpg scan_box=1354,175,1580,244 size=700x214
2026-12-02 08:57:54 UTC  CROP  P07 P07_c01.jpg scan_box=506,253,565,311 size=700x688
2026-12-02 08:57:54 UTC  CROP  P08 P08_c01.jpg scan_box=565,253,719,324 size=700x323
2026-12-02 08:57:54 UTC  CROP  P09 P09_c01.jpg scan_box=828,251,1034,316 size=700x221
2026-12-02 08:57:54 UTC  CROP  P12 P12_c01.jpg scan_box=304,582,583,720 size=700x346 on=page.jpg
2026-12-02 08:57:54 UTC  CROP  P13 P13_c01.jpg scan_box=583,611,935,707 size=700x191
2026-12-02 08:57:54 UTC  CROP  P14 P14_c01.jpg scan_box=983,608,1085,668 size=700x412
2026-12-02 08:57:55 UTC  CROP  P17 P17_c01.jpg scan_box=1149,881,1544,971 size=700x159
2026-12-02 08:57:55 UTC  CROP  P18 P18_c01.jpg scan_box=566,1013,741,1120 size=700x428
2026-12-02 08:58:48 UTC  READINGS  places=14 letters=28 seen_sha256=8c9625cb01f5a9d37dd5424aa8c5d4937886d0e99a874ee66641800d23ca5eb9
2026-12-02 09:00:02 UTC  APPLY  places=14 changed=3 page_sha256=c4864b4ce23b0da4d53617156bfddbf475ca93fc8283e4632c2248abf3995b68 answers_sha256=4da2edcb5d1f719e2c00d86c564dad53fc91f2fab666d2e7a8df7910392db6c8 unknown_commands=0
2026-12-02 09:00:02 UTC  DONE  all conditions hold
2026-12-02 09:34:20 UTC  DONE  all conditions hold
```
