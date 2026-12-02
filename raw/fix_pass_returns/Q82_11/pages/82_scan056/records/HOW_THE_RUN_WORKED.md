# How the run worked: Q82_11_82_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_11_82_056

Page: cote 82, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:30 UTC  PLACES  places=14 pictures=2 his=0 placed_by_map=13
2026-12-02 12:27:42 UTC  CROP  P01 P01_c01.jpg scan_box=407,59,473,190 size=353x700
2026-12-02 12:27:42 UTC  CROP  P02 P02_c01.jpg scan_box=704,12,874,74 size=700x255
2026-12-02 12:27:42 UTC  CROP  P02 P02_c02.jpg scan_box=913,14,1425,86 size=700x98
2026-12-02 12:27:43 UTC  CROP  P03 P03_c01.jpg scan_box=1447,79,1539,181 size=631x700
2026-12-02 12:27:43 UTC  CROP  P04 P04_c01.jpg scan_box=1072,146,1136,258 size=400x700
2026-12-02 12:27:43 UTC  CROP  P05 P05_c01.jpg scan_box=1006,228,1471,377 size=700x224
2026-12-02 12:27:44 UTC  CROP  P06 P06_c01.jpg scan_box=958,370,1125,480 size=700x461
2026-12-02 12:27:44 UTC  CROP  P07 P07_c01.jpg scan_box=295,591,561,661 size=700x184
2026-12-02 12:27:44 UTC  CROP  P08 P08_c01.jpg scan_box=569,532,638,659 size=380x700
2026-12-02 12:27:44 UTC  CROP  P09 P09_c01.jpg scan_box=512,645,579,768 size=381x700
2026-12-02 12:27:45 UTC  CROP  P10 P10_c01.jpg scan_box=827,613,1010,765 size=700x581
2026-12-02 12:27:45 UTC  CROP  P11 P11_c01.jpg scan_box=609,733,700,876 size=445x700
2026-12-02 12:27:45 UTC  CROP  P12 P12_c01.jpg scan_box=1225,725,1412,861 size=700x509
2026-12-02 12:27:45 UTC  CROP  P13 P13_c01.jpg scan_box=615,868,870,929 size=700x167
2026-12-02 12:27:46 UTC  CROP  P14 P14_c01.jpg scan_box=31,468,277,746 size=619x700 on=G02
2026-12-02 12:29:41 UTC  READINGS  places=14 letters=28 seen_sha256=17bd4042a5f3ab9d2fc0a5d1ed74e0008850d46766249ae63d3f5f97db646d01
2026-12-02 12:30:49 UTC  CROP  P02 P02_c03.jpg scan_box=774,10,982,72 size=700x209
2026-12-02 12:30:49 UTC  CROP  P09 P09_c02.jpg scan_box=328,652,565,765 size=700x334
2026-12-02 12:30:49 UTC  CROP  P02 P02_c04.jpg scan_box=1238,13,1664,79 size=700x108
2026-12-02 12:33:15 UTC  APPLY  places=14 changed=6 page_sha256=83da736a0afd8aaf30f1e32bf76a2ab4dc6af22540f2d191412d0c7c446b2d50 answers_sha256=f119ea188633399f62579647c2a0467c54097e1bc803b24cbd77c646f2e7c660 unknown_commands=0
2026-12-02 12:33:15 UTC  DONE  all conditions hold
2026-12-02 13:07:21 UTC  DONE  all conditions hold
```
