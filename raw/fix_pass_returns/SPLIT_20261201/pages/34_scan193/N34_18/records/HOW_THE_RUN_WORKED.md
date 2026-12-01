# How the run worked: N34_18_34_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_18_34_193

Page: cote 34, scan 193. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:50:07 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-01 17:50:42 UTC  CROP  P05 P05_c01.jpg scan_box=232,223,661,314 size=700x148
2026-12-01 17:50:43 UTC  CROP  P13 P13_c01.jpg scan_box=1380,776,1547,877 size=700x423
2026-12-01 17:50:43 UTC  CROP  P14 P14_c01.jpg scan_box=449,1082,516,1193 size=423x700
2026-12-01 17:50:43 UTC  CROP  P19 P19_c01.jpg scan_box=318,1634,675,1709 size=700x147
2026-12-01 17:50:44 UTC  CROP  P21 P21_c01.jpg scan_box=761,1667,1129,1827 size=700x304
2026-12-01 17:50:44 UTC  CROP  P21 P21_c02.jpg scan_box=1123,1695,1651,1780 size=700x113
2026-12-01 17:50:44 UTC  CROP  P22 P22_c01.jpg scan_box=1010,1804,1384,1887 size=700x155
2026-12-01 17:50:44 UTC  CROP  P14 P14_c02.jpg scan_box=1271,1063,1361,1162 size=636x700
2026-12-01 17:51:20 UTC  READINGS  places=6 letters=10 seen_sha256=22864b127314a1451cfd35d1d84479085d19cabfb61877537348c5014ff3ee9f
2026-12-01 17:52:19 UTC  CROP  P22 P22_c02.jpg scan_box=1009,1798,1673,1890 size=700x97
2026-12-01 17:52:57 UTC  APPLY  places=6 changed=3 page_sha256=eb545591650d4e67aebaf4f11d71f462e62421075c7f9a8a5836cc6f5e205cf4 answers_sha256=8e9478982a4f1fbc2c56e6292ea51ef1f444df171fb1630ee32fdff08b60dd2b unknown_commands=0
2026-12-01 17:52:57 UTC  DONE  all conditions hold
2026-12-01 18:02:40 UTC  DONE  all conditions hold
```
