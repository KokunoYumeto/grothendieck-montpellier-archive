# How the run worked: Q12s_03_12_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_03_12_039

Page: cote 12, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:34 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=20
2026-12-02 15:48:26 UTC  CROP  P01 P01_c01.jpg scan_box=297,15,933,183 size=700x185 on=page.jpg
2026-12-02 15:48:27 UTC  CROP  P02 P02_c01.jpg scan_box=1018,313,1537,423 size=700x148
2026-12-02 15:48:27 UTC  CROP  P04 P04_c01.jpg scan_box=812,683,1049,826 size=700x422
2026-12-02 15:48:27 UTC  CROP  P06 P06_c01.jpg scan_box=833,1007,1123,1092 size=700x205
2026-12-02 15:48:28 UTC  CROP  P06 P06_c02.jpg scan_box=1108,1010,1285,1072 size=700x245
2026-12-02 15:48:28 UTC  CROP  P09 P09_c01.jpg scan_box=335,1323,420,1419 size=620x700
2026-12-02 15:48:29 UTC  CROP  P12 P12_c01.jpg scan_box=645,1362,782,1443 size=700x414
2026-12-02 15:48:29 UTC  CROP  P13 P13_c01.jpg scan_box=773,1356,1234,1447 size=700x138
2026-12-02 15:48:30 UTC  CROP  P15 P15_c01.jpg scan_box=476,1527,775,1628 size=700x236
2026-12-02 15:48:30 UTC  CROP  P19 P19_c01.jpg scan_box=734,1768,815,1816 size=700x415
2026-12-02 15:48:31 UTC  CROP  P20 P20_c01.jpg scan_box=947,1825,1100,1964 size=700x636
2026-12-02 15:48:31 UTC  CROP  P20 P20_c02.jpg scan_box=1450,1800,1662,2006 size=700x680
2026-12-02 15:49:30 UTC  CROP  P01 P01_c02.jpg scan_box=776,72,1656,183 size=700x88 on=page.jpg
2026-12-02 15:49:30 UTC  CROP  P06 P06_c03.jpg scan_box=587,1001,770,1079 size=700x298
2026-12-02 15:49:31 UTC  CROP  P13 P13_c02.jpg scan_box=1242,1328,1662,1407 size=700x132
2026-12-02 15:51:03 UTC  READINGS  places=11 letters=13 seen_sha256=be746835e054f9d22301624ad47b2484972c1ae2eeb8bf4fcb11af9e140dd16d
2026-12-02 15:53:33 UTC  CROP  P05 P05_c01.jpg scan_box=799,853,1170,959 size=700x200 on=G03
2026-12-02 15:54:34 UTC  APPLY  places=11 changed=7 page_sha256=b54a717a9e60c960003a0259ac3d00f8de9d7c91af234c4c7916895db81f8eb3 answers_sha256=9467e84e3528cc2626f7b98d20883212fb56d69bfcf2d70762b35eaf1610790d unknown_commands=0
2026-12-02 15:54:34 UTC  DONE  all conditions hold
```
