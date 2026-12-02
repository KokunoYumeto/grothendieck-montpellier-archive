# How the run worked: P79_09_79_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_09_79_167

Page: cote 79, scan 167. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:35 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=34
2026-12-02 08:11:38 UTC  CROP  P01 P01_c01.jpg scan_box=579,52,869,122 size=700x169
2026-12-02 08:11:39 UTC  CROP  P03 P03_c01.jpg scan_box=645,122,766,200 size=700x451
2026-12-02 08:11:39 UTC  CROP  P05 P05_c01.jpg scan_box=1279,198,1584,275 size=700x177
2026-12-02 08:11:39 UTC  CROP  P08 P08_c01.jpg scan_box=1211,268,1442,363 size=700x288
2026-12-02 08:11:39 UTC  CROP  P09 P09_c01.jpg scan_box=284,384,367,492 size=538x700
2026-12-02 08:11:39 UTC  CROP  P11 P11_c01.jpg scan_box=1227,343,1577,437 size=700x188
2026-12-02 08:11:39 UTC  CROP  P13 P13_c01.jpg scan_box=693,479,791,559 size=700x571
2026-12-02 08:11:39 UTC  CROP  P14 P14_c01.jpg scan_box=1382,527,1594,630 size=700x340
2026-12-02 08:11:40 UTC  CROP  P15 P15_c01.jpg scan_box=285,666,537,750 size=700x233
2026-12-02 08:11:40 UTC  CROP  P16 P16_c01.jpg scan_box=653,652,826,725 size=700x295
2026-12-02 08:11:40 UTC  CROP  P19 P19_c01.jpg scan_box=1108,711,1164,779 size=576x700
2026-12-02 08:11:40 UTC  CROP  P20 P20_c01.jpg scan_box=1164,708,1334,778 size=700x288
2026-12-02 08:11:40 UTC  CROP  P24 P24_c01.jpg scan_box=899,809,1272,894 size=700x160
2026-12-02 08:11:40 UTC  CROP  P25 P25_c01.jpg scan_box=1376,762,1642,854 size=700x242
2026-12-02 08:11:40 UTC  CROP  P27 P27_c01.jpg scan_box=552,1083,1069,1186 size=700x139
2026-12-02 08:11:41 UTC  CROP  P33 P33_c01.jpg scan_box=705,1572,1147,1684 size=700x177
2026-12-02 08:11:41 UTC  CROP  P33 P33_c02.jpg scan_box=627,1673,1237,1771 size=700x112
2026-12-02 08:11:41 UTC  CROP  P33 P33_c03.jpg scan_box=779,1792,1163,1966 size=700x317
2026-12-02 08:11:41 UTC  CROP  P34 P34_c01.jpg scan_box=845,2085,1410,2191 size=700x131
2026-12-02 08:13:08 UTC  CROP  P33 P33_c04.jpg scan_box=746,1671,821,1758 size=603x700
2026-12-02 08:13:43 UTC  READINGS  places=18 letters=35 seen_sha256=dafd9dbec6a922c42c77e38d1f00761684fdade4363d272aba118786be29e1c6
2026-12-02 08:14:31 UTC  CROP  P16 P16_c02.jpg scan_box=689,660,790,721 size=700x423
2026-12-02 08:17:50 UTC  APPLY  places=18 changed=8 page_sha256=cf6f7cbe8d4ca4fc0dc8a1289abb2bae79eb3985c92bd59eea9df31f5e4dd040 answers_sha256=9d6e255f0c6ff351223bc71e6c067ab6d8bc90acb70f415f6b7ffc699c8e576b unknown_commands=0
2026-12-02 08:17:50 UTC  DONE  all conditions hold
2026-12-02 08:32:30 UTC  DONE  all conditions hold
```
