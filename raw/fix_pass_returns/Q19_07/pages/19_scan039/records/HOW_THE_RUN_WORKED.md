# How the run worked: Q19_07_19_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_07_19_039

Page: cote 19, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:05 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=8
2026-12-02 12:18:36 UTC  CROP  P01 P01_c01.jpg scan_box=1270,15,1682,134 size=700x202
2026-12-02 12:18:37 UTC  CROP  P02 P02_c01.jpg scan_box=892,642,1191,732 size=700x211 on=G02
2026-12-02 12:18:37 UTC  CROP  P02 P02_c02.jpg scan_box=1229,600,1617,681 size=700x146 on=G02
2026-12-02 12:18:37 UTC  CROP  P03 P03_c01.jpg scan_box=263,862,625,942 size=700x155 on=G02
2026-12-02 12:18:37 UTC  CROP  P03 P03_c02.jpg scan_box=618,720,1077,817 size=700x148 on=G02
2026-12-02 12:18:37 UTC  CROP  P04 P04_c01.jpg scan_box=1314,1028,1614,1150 size=700x285 on=G03
2026-12-02 12:18:37 UTC  CROP  P04 P04_c02.jpg scan_box=1361,1146,1640,1226 size=700x201 on=G03
2026-12-02 12:18:38 UTC  CROP  P05 P05_c01.jpg scan_box=859,526,961,627 size=700x693 on=G02
2026-12-02 12:18:38 UTC  CROP  P06 P06_c01.jpg scan_box=290,244,380,320 size=700x591 on=G01
2026-12-02 12:18:38 UTC  CROP  P07 P07_c01.jpg scan_box=309,1540,583,1662 size=700x312
2026-12-02 12:18:38 UTC  CROP  P08 P08_c01.jpg scan_box=344,1882,534,1997 size=700x424
2026-12-02 12:18:39 UTC  CROP  P08 P08_c02.jpg scan_box=519,2036,613,2120 size=700x626
2026-12-02 12:20:09 UTC  READINGS  places=8 letters=16 seen_sha256=e40a2fe43432371675e160c1f7e635559f788753fe421644441caae0040fe30b
2026-12-02 12:21:22 UTC  CROP  P04 P04_c03.jpg scan_box=672,1139,1008,1231 size=700x192 on=G03
2026-12-02 12:22:36 UTC  APPLY  places=8 changed=4 page_sha256=182b29f48c8a10966beae6b063ba3c61082fe65c566d28356ce63dbc325fb6d6 answers_sha256=ad8ffcbee70b24a4774a38ab7b0b5ac8a9f3362dc94642bd1b614ad47230096b unknown_commands=0
2026-12-02 12:22:36 UTC  DONE  all conditions hold
2026-12-02 12:43:23 UTC  DONE  all conditions hold
2026-12-02 12:45:38 UTC  DONE  all conditions hold
```
