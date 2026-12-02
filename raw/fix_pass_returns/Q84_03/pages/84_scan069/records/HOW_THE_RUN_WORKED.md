# How the run worked: Q84_03_84_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_03_84_069

Page: cote 84, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:37 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=8
2026-12-02 12:28:57 UTC  CROP  P01 P01_c01.jpg scan_box=956,162,1187,265 size=700x312
2026-12-02 12:28:57 UTC  CROP  P03 P03_c01.jpg scan_box=811,869,1157,963 size=700x190
2026-12-02 12:28:57 UTC  CROP  P03 P03_c02.jpg scan_box=1026,974,1147,1061 size=700x503
2026-12-02 12:28:57 UTC  CROP  P04 P04_c01.jpg scan_box=532,1280,875,1388 size=700x220
2026-12-02 12:28:58 UTC  CROP  P05 P05_c01.jpg scan_box=569,1488,863,1633 size=700x345
2026-12-02 12:28:58 UTC  CROP  P05 P05_c02.jpg scan_box=563,1631,922,1825 size=700x378
2026-12-02 12:28:58 UTC  CROP  P05 P05_c03.jpg scan_box=1334,1577,1562,1702 size=700x384
2026-12-02 12:28:58 UTC  CROP  P06 P06_c01.jpg scan_box=605,1861,946,2036 size=700x359
2026-12-02 12:28:59 UTC  CROP  P08 P08_c01.jpg scan_box=1175,2106,1273,2186 size=700x571
2026-12-02 12:28:59 UTC  CROP  P08 P08_c02.jpg scan_box=1455,2141,1592,2250 size=700x557
2026-12-02 12:28:59 UTC  CROP  P08 P08_c03.jpg scan_box=1039,2278,1483,2341 size=700x99
2026-12-02 12:30:05 UTC  CROP  P08 P08_c04.jpg scan_box=885,2243,1094,2309 size=700x221
2026-12-02 12:30:48 UTC  READINGS  places=7 letters=13 seen_sha256=978b23f3070299a6163f40fb70759bd8b1cb410b5461ca1e05a18f3beb5b9410
2026-12-02 12:32:53 UTC  APPLY  places=7 changed=4 page_sha256=09f73afabc3b61617d826c8e786aa09f3fc500b1ceb1c0f7c2f8e61538cf315e answers_sha256=d4960050d88f38ae0d4b4e565857532b9518a071b754630a5bdc78c4e5d82214 unknown_commands=0
2026-12-02 12:32:54 UTC  DONE  all conditions hold
2026-12-02 13:00:04 UTC  DONE  all conditions hold
```
