# How the run worked: Q23_16_23_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_16_23_014

Page: cote 23, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:56 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 11:32:45 UTC  CROP  P01 P01_c01.jpg scan_box=916,68,1036,137 size=700x402
2026-12-02 11:32:45 UTC  CROP  P02 P02_c01.jpg scan_box=1542,81,1650,141 size=700x389
2026-12-02 11:32:45 UTC  CROP  P03 P03_c01.jpg scan_box=571,254,800,349 size=700x290
2026-12-02 11:32:45 UTC  CROP  P04 P04_c01.jpg scan_box=878,472,990,540 size=700x425
2026-12-02 11:32:45 UTC  CROP  P05 P05_c01.jpg scan_box=357,554,709,657 size=700x205
2026-12-02 11:32:45 UTC  CROP  P06 P06_c01.jpg scan_box=723,683,902,751 size=700x266
2026-12-02 11:32:45 UTC  CROP  P07 P07_c01.jpg scan_box=575,449,699,695 size=353x700
2026-12-02 11:32:46 UTC  CROP  P08 P08_c01.jpg scan_box=922,756,1019,844 size=700x635
2026-12-02 11:32:46 UTC  CROP  P09 P09_c01.jpg scan_box=1459,960,1577,1038 size=700x463
2026-12-02 11:32:46 UTC  CROP  P10 P10_c01.jpg scan_box=896,1530,1384,1634 size=700x149
2026-12-02 11:32:46 UTC  CROP  P11 P11_c01.jpg scan_box=1049,1618,1565,1732 size=700x155
2026-12-02 11:32:46 UTC  CROP  P12 P12_c01.jpg scan_box=1466,1669,1729,1729 size=700x160
2026-12-02 11:32:46 UTC  CROP  P15 P15_c01.jpg scan_box=1320,1759,1451,1835 size=700x406
2026-12-02 11:32:47 UTC  CROP  P16 P16_c01.jpg scan_box=1069,1812,1264,1871 size=700x212
2026-12-02 11:32:47 UTC  CROP  P17 P17_c01.jpg scan_box=806,1886,1213,1957 size=700x122
2026-12-02 11:32:47 UTC  CROP  P17 P17_c02.jpg scan_box=520,1960,603,2061 size=575x700
2026-12-02 11:32:47 UTC  CROP  P19 P19_c01.jpg scan_box=1319,2044,1643,2117 size=700x158
2026-12-02 11:32:47 UTC  CROP  P19 P19_c02.jpg scan_box=448,2133,1310,2197 size=700x52
2026-12-02 11:32:47 UTC  CROP  P20 P20_c01.jpg scan_box=1352,2125,1447,2195 size=700x516
2026-12-02 11:32:48 UTC  CROP  P21 P21_c01.jpg scan_box=1460,2134,1595,2197 size=700x327
2026-12-02 11:34:47 UTC  READINGS  places=19 letters=38 seen_sha256=e31d45820aedf84b2313cbf8bd46a5d48b5a999ec41ea5f9a453c9c9f6f6d320
2026-12-02 11:36:42 UTC  CROP  P01 P01_c02.jpg scan_box=796,38,872,165 size=419x700
2026-12-02 11:36:42 UTC  CROP  P19 P19_c03.jpg scan_box=877,2134,1306,2195 size=700x100
2026-12-02 11:39:30 UTC  APPLY  places=19 changed=2 page_sha256=98460a2435ddcd4589106574f99c73cb8f23bc44d23dd5ba5398e1b5a687d005 answers_sha256=219e271441a1a7434ccce715293b2a89e1897ed3bf835951d177555c8ec9ed91 unknown_commands=0
2026-12-02 11:39:30 UTC  DONE  all conditions hold
2026-12-02 12:01:11 UTC  APPLY  places=19 changed=2 page_sha256=98460a2435ddcd4589106574f99c73cb8f23bc44d23dd5ba5398e1b5a687d005 answers_sha256=2d71e618fdcc82d07979374aede3efa88d35d7b610b3089fdb670d37854e140e unknown_commands=0
2026-12-02 12:01:11 UTC  DONE  all conditions hold
2026-12-02 12:02:19 UTC  DONE  all conditions hold
```
