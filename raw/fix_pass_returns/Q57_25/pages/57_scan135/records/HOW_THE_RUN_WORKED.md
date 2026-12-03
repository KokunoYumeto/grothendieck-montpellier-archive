# How the run worked: Q57_25_57_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_25_57_135

Page: cote 57, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G04 x0.83)), X02 (none (G04 x0.83)).

## The log

```
2026-12-03 15:08:15 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=18
2026-12-03 15:09:32 UTC  CROP  P01 P01_c01.jpg scan_box=512,92,996,276 size=700x266
2026-12-03 15:09:33 UTC  CROP  P02 P02_c01.jpg scan_box=717,549,1182,638 size=700x134
2026-12-03 15:09:33 UTC  CROP  P03 P03_c01.jpg scan_box=1072,557,1187,640 size=700x505
2026-12-03 15:09:33 UTC  CROP  P04 P04_c01.jpg scan_box=541,665,745,747 size=700x281
2026-12-03 15:09:33 UTC  CROP  P06 P06_c01.jpg scan_box=1352,821,1635,918 size=700x240
2026-12-03 15:09:34 UTC  CROP  P07 P07_c01.jpg scan_box=340,962,707,1059 size=700x185
2026-12-03 15:09:34 UTC  CROP  P08 P08_c01.jpg scan_box=897,1058,1316,1166 size=700x180
2026-12-03 15:09:34 UTC  CROP  P09 P09_c01.jpg scan_box=1459,1184,1776,1285 size=700x223
2026-12-03 15:09:34 UTC  CROP  P10 P10_c01.jpg scan_box=1402,1306,1635,1395 size=700x267
2026-12-03 15:09:34 UTC  CROP  P11 P11_c01.jpg scan_box=605,1414,967,1508 size=700x182
2026-12-03 15:09:35 UTC  CROP  P13 P13_c01.jpg scan_box=379,1527,729,1604 size=700x154
2026-12-03 15:09:35 UTC  CROP  P15 P15_c01.jpg scan_box=384,1717,790,1816 size=700x171
2026-12-03 15:09:35 UTC  CROP  P16 P16_c01.jpg scan_box=386,1822,498,1927 size=700x656
2026-12-03 15:09:35 UTC  CROP  P17 P17_c01.jpg scan_box=522,1812,645,1910 size=700x558
2026-12-03 15:09:36 UTC  CROP  P18 P18_c01.jpg scan_box=987,1800,1331,1897 size=700x197
2026-12-03 15:09:36 UTC  CROP  P19 P19_c01.jpg scan_box=52,1447,550,1601 size=700x216
2026-12-03 15:09:36 UTC  CROP  P19 P19_c02.jpg scan_box=42,1591,411,1868 size=700x525
2026-12-03 15:09:36 UTC  CROP  P19 P19_c03.jpg scan_box=37,1863,405,2029 size=700x316
2026-12-03 15:12:04 UTC  READINGS  places=17 letters=34 seen_sha256=0932072df21642ab0ba74c55dd6ec1172cc90d6ff92c7a408c7370a178ce0a65
2026-12-03 15:14:53 UTC  CROP  P03 P03_c02.jpg scan_box=340,669,435,742 size=700x538
2026-12-03 15:14:53 UTC  CROP  P09 P09_c02.jpg scan_box=1618,1211,1720,1271 size=700x412
2026-12-03 15:14:53 UTC  CROP  P19 P19_c04.jpg scan_box=66,1804,182,1872 size=700x410
2026-12-03 15:17:03 UTC  APPLY  places=17 changed=12 page_sha256=b602d08f9386190ca069651cdb6538481890ea50bba3d76af2812a95d1303170 answers_sha256=9c818f968d2966f012610df0b8c77d86dc161705f77cac785c448e87a05a488d unknown_commands=0
2026-12-03 15:17:03 UTC  DONE  all conditions hold
2026-12-03 15:32:29 UTC  DONE  all conditions hold
```
