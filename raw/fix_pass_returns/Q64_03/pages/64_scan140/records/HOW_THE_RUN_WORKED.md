# How the run worked: Q64_03_64_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_03_64_140

Page: cote 64, scan 140. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P07 (none (G03 x1.00)).

## The log

```
2026-12-02 12:49:11 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-02 12:50:54 UTC  CROP  P01 P01_c01.jpg scan_box=411,57,632,141 size=700x266
2026-12-02 12:50:54 UTC  CROP  P03 P03_c01.jpg scan_box=624,413,1154,530 size=700x155
2026-12-02 12:50:55 UTC  CROP  P06 P06_c01.jpg scan_box=908,728,1079,830 size=700x418
2026-12-02 12:50:55 UTC  CROP  P08 P08_c01.jpg scan_box=830,1026,958,1108 size=700x448
2026-12-02 12:50:55 UTC  CROP  P09 P09_c01.jpg scan_box=1301,970,1593,1105 size=700x324
2026-12-02 12:50:55 UTC  CROP  P10 P10_c01.jpg scan_box=1085,1351,1596,1467 size=700x159
2026-12-02 12:50:56 UTC  CROP  P11 P11_c01.jpg scan_box=433,1634,1004,1748 size=700x140
2026-12-02 12:50:56 UTC  CROP  P11 P11_c02.jpg scan_box=1254,1638,1591,1750 size=700x233
2026-12-02 12:50:56 UTC  CROP  P12 P12_c01.jpg scan_box=1049,1749,1124,1832 size=633x700
2026-12-02 12:50:56 UTC  CROP  P13 P13_c01.jpg scan_box=577,1990,645,2089 size=481x700
2026-12-02 12:50:56 UTC  CROP  P15 P15_c01.jpg scan_box=1028,2052,1498,2152 size=700x149
2026-12-02 12:50:57 UTC  CROP  P16 P16_c01.jpg scan_box=246,2133,687,2241 size=700x171
2026-12-02 12:50:57 UTC  CROP  P18 P18_c01.jpg scan_box=18,1749,457,2325 size=534x700 on=G05
2026-12-02 12:50:57 UTC  CROP  X01 X01_c01.jpg scan_box=1253,137,1354,240 size=686x700 on=G01
2026-12-02 12:50:57 UTC  CROP  X02 X02_c01.jpg scan_box=383,546,781,653 size=700x188 on=G01
2026-12-02 12:50:57 UTC  CROP  X03 X03_c01.jpg scan_box=552,2070,967,2169 size=700x167 on=G05
2026-12-02 12:53:20 UTC  READINGS  places=13 letters=26 seen_sha256=adb557d61dbfea210e602417523e75de9b02d93540b64dd84a9bc38eeeffe8e4
2026-12-02 12:57:45 UTC  APPLY  places=13 changed=9 page_sha256=374aa5fb89c0e70c1fbe79d695021625a1a3dfc334f86b3075d88775567b0534 answers_sha256=8de46c017cabaf8b6b9990a3bfe0b0b6b3240dfb1eca166763b7175d1bb9dc6a unknown_commands=0
2026-12-02 12:57:45 UTC  DONE  all conditions hold
2026-12-02 13:02:02 UTC  APPLY  places=13 changed=9 page_sha256=374aa5fb89c0e70c1fbe79d695021625a1a3dfc334f86b3075d88775567b0534 answers_sha256=bb81d18ba487a2e3fb8df4a8c3d155ee6acc78864530b6d2130e8a98e2cf0923 unknown_commands=0
2026-12-02 13:02:02 UTC  DONE  all conditions hold
2026-12-02 13:04:40 UTC  DONE  all conditions hold
2026-12-02 13:06:23 UTC  DONE  all conditions hold
```
