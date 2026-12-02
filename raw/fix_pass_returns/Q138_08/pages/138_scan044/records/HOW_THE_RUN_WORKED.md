# How the run worked: Q138_08_138_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_08_138_044

Page: cote 138, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:57 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-02 13:00:34 UTC  CROP  P02 P02_c01.jpg scan_box=401,136,607,229 size=700x316
2026-12-02 13:00:34 UTC  CROP  P05 P05_c01.jpg scan_box=505,847,1002,946 size=700x139
2026-12-02 13:00:35 UTC  CROP  P06 P06_c01.jpg scan_box=614,936,837,1004 size=700x213
2026-12-02 13:00:35 UTC  CROP  P07 P07_c01.jpg scan_box=262,1108,337,1195 size=603x700 on=G02
2026-12-02 13:00:36 UTC  CROP  P08 P08_c01.jpg scan_box=313,1094,549,1197 size=700x306 on=G02
2026-12-02 13:00:36 UTC  CROP  P10 P10_c01.jpg scan_box=1220,1248,1647,1396 size=700x243 on=page.jpg
2026-12-02 13:00:36 UTC  CROP  P11 P11_c01.jpg scan_box=1053,1475,1220,1573 size=700x411
2026-12-02 13:00:36 UTC  CROP  P16 P16_c01.jpg scan_box=1264,1616,1506,1722 size=700x307
2026-12-02 13:00:36 UTC  CROP  P18 P18_c01.jpg scan_box=794,1777,1208,1875 size=700x166 on=G05
2026-12-02 13:00:37 UTC  CROP  P19 P19_c01.jpg scan_box=1197,1779,1490,1864 size=700x203 on=G05
2026-12-02 13:00:37 UTC  CROP  P20 P20_c01.jpg scan_box=1389,1855,1564,1964 size=700x436 on=G05
2026-12-02 13:00:37 UTC  CROP  P21 P21_c01.jpg scan_box=79,1176,327,1671 size=351x700 on=page.jpg
2026-12-02 13:00:38 UTC  CROP  P22 P22_c01.jpg scan_box=37,1679,637,1969 size=700x338 on=G05
2026-12-02 13:00:38 UTC  CROP  P22 P22_c02.jpg scan_box=45,2061,610,2241 size=700x223 on=G06
2026-12-02 13:00:38 UTC  CROP  P22 P22_c03.jpg scan_box=41,2229,479,2361 size=700x211 on=G06
2026-12-02 13:00:38 UTC  CROP  P22 P22_c04.jpg scan_box=412,2219,829,2360 size=700x237 on=G06
2026-12-02 13:02:45 UTC  READINGS  places=13 letters=23 seen_sha256=bc54b7692bca6b7c0d5bd8d6c796d88a4ab6a98489ce9e7eff93e9de0cd63ef2
2026-12-02 13:05:55 UTC  CROP  X01 X01_c01.jpg scan_box=79,1184,323,1711 size=324x700 on=page.jpg
2026-12-02 13:07:43 UTC  APPLY  places=13 changed=7 page_sha256=8b9dbaa8077a947ce2ea77866a1f4dad0c1fe02272c0ea797aa10c8e703cb5ce answers_sha256=b8ce26fd272ae0e0b5343a89ab8dfd378043da59eab6708c0d9bc43c66c9b923 unknown_commands=0
2026-12-02 13:07:43 UTC  DONE  all conditions hold
2026-12-02 13:27:31 UTC  DONE  all conditions hold
```
