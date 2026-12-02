# How the run worked: Q135_02_135_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_02_135_011

Page: cote 135, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:02 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=27
2026-12-02 09:06:39 UTC  CROP  P01 P01_c01.jpg scan_box=320,55,522,130 size=700x260
2026-12-02 09:06:39 UTC  CROP  P02 P02_c01.jpg scan_box=688,144,778,210 size=700x513
2026-12-02 09:06:40 UTC  CROP  P03 P03_c01.jpg scan_box=467,316,769,379 size=700x146
2026-12-02 09:06:40 UTC  CROP  P05 P05_c01.jpg scan_box=940,376,1075,463 size=700x451
2026-12-02 09:06:40 UTC  CROP  P07 P07_c01.jpg scan_box=288,492,417,567 size=700x407
2026-12-02 09:06:40 UTC  CROP  P08 P08_c01.jpg scan_box=1042,486,1165,563 size=700x438
2026-12-02 09:06:40 UTC  CROP  P10 P10_c01.jpg scan_box=1306,554,1428,629 size=700x430
2026-12-02 09:06:40 UTC  CROP  P12 P12_c01.jpg scan_box=585,827,684,900 size=700x516
2026-12-02 09:06:40 UTC  CROP  P12 P12_c02.jpg scan_box=622,907,714,980 size=700x555
2026-12-02 09:06:41 UTC  CROP  P12 P12_c03.jpg scan_box=836,822,995,895 size=700x321
2026-12-02 09:06:41 UTC  CROP  P17 P17_c01.jpg scan_box=1376,1388,1591,1461 size=700x238
2026-12-02 09:06:41 UTC  CROP  P18 P18_c01.jpg scan_box=349,1707,570,1785 size=700x247
2026-12-02 09:06:41 UTC  CROP  P19 P19_c01.jpg scan_box=820,1694,1085,1785 size=700x240
2026-12-02 09:06:41 UTC  CROP  P22 P22_c01.jpg scan_box=349,2072,869,2158 size=700x116
2026-12-02 09:06:42 UTC  CROP  P23 P23_c01.jpg scan_box=1192,2062,1291,2138 size=700x537
2026-12-02 09:06:42 UTC  CROP  P24 P24_c01.jpg scan_box=357,2163,453,2225 size=700x452
2026-12-02 09:06:42 UTC  CROP  P25 P25_c01.jpg scan_box=1068,2143,1319,2231 size=700x245
2026-12-02 09:06:42 UTC  CROP  P27 P27_c01.jpg scan_box=1030,2232,1437,2343 size=700x191
2026-12-02 09:07:51 UTC  READINGS  places=21 letters=39 seen_sha256=5f8973b581df9d43552d5f9903f3dcc000e5b1c37b68a398546de512e2be5273
2026-12-02 09:08:54 UTC  CROP  P22 P22_c02.jpg scan_box=906,2071,1047,2136 size=700x323
2026-12-02 09:08:54 UTC  CROP  P27 P27_c02.jpg scan_box=1113,2286,1647,2346 size=700x79
2026-12-02 09:09:44 UTC  CROP  P27 P27_c03.jpg scan_box=1293,2289,1455,2343 size=700x233
2026-12-02 09:12:03 UTC  APPLY  places=21 changed=9 page_sha256=39641bcd4b48e001773f5094c4eb569745f3fec533f0713e5ebf5a9fbe723518 answers_sha256=3771adce9a843112b9f32573358fcb15f09427ae41904982f4c2d1b9a0bcd95c unknown_commands=0
2026-12-02 09:12:03 UTC  DONE  all conditions hold
2026-12-02 09:40:38 UTC  DONE  all conditions hold
2026-12-02 09:42:16 UTC  DONE  all conditions hold
```
