# How the run worked: Q91_15_91_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_15_91_111

Page: cote 91, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:58 UTC.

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
| a letter | 1 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P05 (none (G02 x0.94)).

## The log

```
2026-12-02 09:21:32 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=21
2026-12-02 09:22:38 UTC  CROP  P01 P01_c01.jpg scan_box=324,79,816,143 size=700x91
2026-12-02 09:22:39 UTC  CROP  P02 P02_c01.jpg scan_box=1282,26,1669,159 size=700x241
2026-12-02 09:22:39 UTC  CROP  P03 P03_c01.jpg scan_box=210,389,382,467 size=700x317
2026-12-02 09:22:39 UTC  CROP  P06 P06_c01.jpg scan_box=960,465,1386,546 size=700x133
2026-12-02 09:22:39 UTC  CROP  P08 P08_c01.jpg scan_box=1363,632,1627,715 size=700x220
2026-12-02 09:22:39 UTC  CROP  P10 P10_c01.jpg scan_box=254,797,527,885 size=700x226
2026-12-02 09:22:39 UTC  CROP  P13 P13_c01.jpg scan_box=329,991,471,1050 size=700x291
2026-12-02 09:22:39 UTC  CROP  P15 P15_c01.jpg scan_box=655,1138,1227,1219 size=700x99
2026-12-02 09:22:40 UTC  CROP  P16 P16_c01.jpg scan_box=649,1207,729,1278 size=700x621
2026-12-02 09:22:40 UTC  CROP  P18 P18_c01.jpg scan_box=779,1365,1093,1467 size=700x227
2026-12-02 09:22:40 UTC  CROP  P20 P20_c01.jpg scan_box=784,1499,1100,1580 size=700x179
2026-12-02 09:22:40 UTC  CROP  P21 P21_c01.jpg scan_box=356,1514,693,1602 size=700x183
2026-12-02 09:23:22 UTC  READINGS  places=12 letters=23 seen_sha256=7b563b454cd445faf0425b4eae19733e8c530c234ef85e8c2867de31c9fbfdf5
2026-12-02 09:25:12 UTC  CROP  P08 P08_c02.jpg scan_box=1391,601,1673,735 size=700x333 on=page.jpg
2026-12-02 09:25:12 UTC  CROP  P01 P01_c02.jpg scan_box=561,88,792,148 size=700x182
2026-12-02 09:26:31 UTC  APPLY  places=12 changed=9 page_sha256=2c1f193e2b8de9879b285ed5fadd429d9f779d024e05b78cb5c7765b97541b73 answers_sha256=26cd4a5962b2408cbbaefaadedc1f9853bbf50f69f9dfb5d81453a5689d38b70 unknown_commands=0
2026-12-02 09:26:32 UTC  DONE  all conditions hold
2026-12-02 09:45:58 UTC  DONE  all conditions hold
```
