# How the run worked: Q18_02_18_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_02_18_047

Page: cote 18, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:47:04 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=22
2026-12-02 12:49:23 UTC  CROP  P07 P07_c01.jpg scan_box=752,617,993,700 size=700x241
2026-12-02 12:49:23 UTC  CROP  P08 P08_c01.jpg scan_box=1480,653,1540,703 size=700x583
2026-12-02 12:49:24 UTC  CROP  P09 P09_c01.jpg scan_box=213,707,510,814 size=700x252
2026-12-02 12:49:24 UTC  CROP  P09 P09_c02.jpg scan_box=569,706,897,809 size=700x220
2026-12-02 12:49:24 UTC  CROP  P10 P10_c01.jpg scan_box=1471,733,1650,810 size=700x301
2026-12-02 12:49:25 UTC  CROP  P11 P11_c01.jpg scan_box=228,834,435,936 size=700x345
2026-12-02 12:49:25 UTC  CROP  P11 P11_c02.jpg scan_box=477,837,665,932 size=700x354
2026-12-02 12:49:26 UTC  CROP  P13 P13_c01.jpg scan_box=1503,861,1620,927 size=700x395
2026-12-02 12:49:26 UTC  CROP  P15 P15_c01.jpg scan_box=447,1172,610,1299 size=700x545
2026-12-02 12:49:27 UTC  CROP  P20 P20_c01.jpg scan_box=1000,1518,1422,1583 size=700x108
2026-12-02 12:49:27 UTC  CROP  P21 P21_c01.jpg scan_box=530,1621,1074,1752 size=700x169
2026-12-02 12:49:27 UTC  CROP  P21 P21_c02.jpg scan_box=218,1837,624,1924 size=700x150
2026-12-02 12:49:28 UTC  CROP  P21 P21_c03.jpg scan_box=682,1815,1321,1893 size=700x85
2026-12-02 12:49:28 UTC  CROP  P22 P22_c01.jpg scan_box=1114,2023,1192,2118 size=575x700
2026-12-02 12:51:06 UTC  READINGS  places=13 letters=25 seen_sha256=47ef62fd10bdd0f456c8310ac2620c99e2564c8a47f1d2c3a52578ed46e0f2ae
2026-12-02 12:52:26 UTC  CROP  P22 P22_c02.jpg scan_box=903,2034,1190,2117 size=700x202
2026-12-02 12:53:30 UTC  APPLY  places=13 changed=8 page_sha256=0f884d264e98cca7b85b7ac6833bf0b456c2b2d7262d74d7a34a5ea854b196b5 answers_sha256=049f77e15ce7be4af296c7c10c6f8de88d0fb1cc73e38572a7356d4f4f49d882 unknown_commands=0
2026-12-02 12:53:30 UTC  DONE  all conditions hold
2026-12-02 13:10:08 UTC  DONE  all conditions hold
```
