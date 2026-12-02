# How the run worked: Q136sm_09_142_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q136sm_09_142_120

Page: cote 142, scan 120. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:27:52 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=15
2026-12-02 16:28:42 UTC  CROP  P11 P11_c01.jpg scan_box=1181,777,1662,861 size=700x122
2026-12-02 16:28:42 UTC  CROP  P14 P14_c01.jpg scan_box=537,992,1388,1102 size=700x90
2026-12-02 16:28:42 UTC  CROP  P14 P14_c02.jpg scan_box=820,958,1120,1027 size=700x161
2026-12-02 16:28:42 UTC  CROP  P16 P16_c01.jpg scan_box=1290,1082,1543,1171 size=700x246 on=G05
2026-12-02 16:28:42 UTC  CROP  P16 P16_c02.jpg scan_box=1314,1156,1584,1240 size=700x218 on=G05
2026-12-02 16:28:43 UTC  CROP  P17 P17_c01.jpg scan_box=594,1240,1035,1327 size=700x138
2026-12-02 16:28:43 UTC  CROP  P17 P17_c02.jpg scan_box=629,1326,1192,1472 size=700x182
2026-12-02 16:28:43 UTC  CROP  P24 P24_c01.jpg scan_box=115,2149,387,2228 size=700x203
2026-12-02 16:28:43 UTC  CROP  P28 P28_c01.jpg scan_box=1030,2182,1452,2305 size=700x204
2026-12-02 16:28:43 UTC  CROP  P18 P18_c01.jpg scan_box=221,1561,325,1616 size=700x370 on=G06
2026-12-02 16:28:43 UTC  CROP  P22 P22_c01.jpg scan_box=324,1678,538,1758 size=700x262 on=G06
2026-12-02 16:29:27 UTC  READINGS  places=8 letters=9 seen_sha256=137322c1e9567940336bf1391e7b518e7f16fc53a011162ca9df70e7dc92c5ae
2026-12-02 16:30:49 UTC  CROP  P18 P18_c02.jpg scan_box=670,1552,765,1625 size=700x538 on=G06
2026-12-02 16:30:49 UTC  CROP  P16 P16_c03.jpg scan_box=1093,1219,1255,1293 size=700x320 on=G05
2026-12-02 16:30:50 UTC  CROP  X01 X01_c01.jpg scan_box=905,473,1051,545 size=700x345 on=G02
2026-12-02 16:32:44 UTC  APPLY  places=8 changed=3 page_sha256=f17a02d8c62cfbb3f24bb6446c7a0635c537995ff96aab44fade47350f918585 answers_sha256=c548048265537b3a86f95e1677e75b7c6fd0daacc41cdfea76313a1e26dde4e1 unknown_commands=2
2026-12-02 16:32:44 UTC  DONE  all conditions hold
2026-12-02 16:33:16 UTC  APPLY  places=8 changed=3 page_sha256=f45af6d71458c5e63805325c41bcc90b283e38a0fd48ea87892b616bff6199c1 answers_sha256=434a5eeb318fb624392d6016716e119919e4483fa1fb5f9c76861aeafb2a4520 unknown_commands=0
2026-12-02 16:33:16 UTC  DONE  all conditions hold
2026-12-02 16:35:09 UTC  DONE  all conditions hold
```
