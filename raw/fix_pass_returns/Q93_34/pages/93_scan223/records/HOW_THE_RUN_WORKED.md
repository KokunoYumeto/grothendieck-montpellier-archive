# How the run worked: Q93_34_93_223

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_34_93_223

Page: cote 93, scan 223. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:57 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=16
2026-12-02 12:37:29 UTC  CROP  P02 P02_c01.jpg scan_box=583,351,941,471 size=700x235
2026-12-02 12:37:29 UTC  CROP  P02 P02_c02.jpg scan_box=1000,333,1408,473 size=700x240
2026-12-02 12:37:30 UTC  CROP  P03 P03_c01.jpg scan_box=257,492,785,701 size=700x277
2026-12-02 12:37:30 UTC  CROP  P05 P05_c01.jpg scan_box=264,814,435,900 size=700x352
2026-12-02 12:37:30 UTC  CROP  P06 P06_c01.jpg scan_box=1089,767,1271,842 size=700x288
2026-12-02 12:37:30 UTC  CROP  P07 P07_c01.jpg scan_box=934,841,1026,890 size=700x373
2026-12-02 12:37:30 UTC  CROP  P09 P09_c01.jpg scan_box=477,1011,561,1077 size=700x550
2026-12-02 12:37:31 UTC  CROP  P10 P10_c01.jpg scan_box=619,974,924,1071 size=700x223
2026-12-02 12:37:31 UTC  CROP  P10 P10_c02.jpg scan_box=849,1019,961,1084 size=700x406
2026-12-02 12:37:31 UTC  CROP  P11 P11_c01.jpg scan_box=644,1101,1107,1197 size=700x145
2026-12-02 12:37:31 UTC  CROP  P12 P12_c01.jpg scan_box=842,1201,1025,1289 size=700x337
2026-12-02 12:37:32 UTC  CROP  P13 P13_c01.jpg scan_box=595,1398,805,1499 size=700x337
2026-12-02 12:37:32 UTC  CROP  P13 P13_c02.jpg scan_box=809,1334,1031,1489 size=700x489
2026-12-02 12:37:32 UTC  CROP  P14 P14_c01.jpg scan_box=262,1739,356,1829 size=700x670
2026-12-02 12:37:32 UTC  CROP  P15 P15_c01.jpg scan_box=824,1731,1030,1805 size=700x251
2026-12-02 12:37:33 UTC  CROP  P16 P16_c01.jpg scan_box=293,1902,1013,1988 size=700x84
2026-12-02 12:38:36 UTC  CROP  P13 P13_c03.jpg scan_box=234,1433,338,1504 size=700x478
2026-12-02 12:39:12 UTC  READINGS  places=13 letters=23 seen_sha256=c53ad138870027ac10331f9fbb097021547a37f23cfca38dd981872ac1ab9e11
2026-12-02 12:41:05 UTC  APPLY  places=13 changed=7 page_sha256=154bfe5a09fc3ec83b6fff4c4f7f7235653877c34bce9b839b9905fcf257a0e7 answers_sha256=c27d011280034689c75160049649e070d79193f38fac680fe38bee79c66badf4 unknown_commands=0
2026-12-02 12:41:05 UTC  DONE  all conditions hold
2026-12-02 12:59:28 UTC  APPLY  places=13 changed=7 page_sha256=154bfe5a09fc3ec83b6fff4c4f7f7235653877c34bce9b839b9905fcf257a0e7 answers_sha256=dd09a880852645ee9563fe3a1712c8938e3a6aad5d3ee14ff73830d553e937f1 unknown_commands=0
2026-12-02 12:59:28 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
