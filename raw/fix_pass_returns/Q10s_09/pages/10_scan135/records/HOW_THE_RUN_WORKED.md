# How the run worked: Q10s_09_10_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_09_10_135

Page: cote 10, scan 135. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: P20 (none (G04 x1.00)).

## The log

```
2026-12-02 15:57:00 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=25
2026-12-02 15:58:10 UTC  CROP  P01 P01_c01.jpg scan_box=945,457,1183,541 size=700x247 on=G01
2026-12-02 15:58:10 UTC  CROP  P03 P03_c01.jpg scan_box=284,559,555,604 size=700x116
2026-12-02 15:58:10 UTC  CROP  P04 P04_c01.jpg scan_box=1317,533,1525,617 size=700x283 on=G01
2026-12-02 15:58:10 UTC  CROP  P05 P05_c01.jpg scan_box=351,595,616,640 size=700x119
2026-12-02 15:58:11 UTC  CROP  P06 P06_c01.jpg scan_box=481,625,656,689 size=700x256 on=G01
2026-12-02 15:58:11 UTC  CROP  P11 P11_c01.jpg scan_box=216,872,910,944 size=700x73 on=G03
2026-12-02 15:58:11 UTC  CROP  P11 P11_c02.jpg scan_box=903,872,1636,936 size=700x61 on=G03
2026-12-02 15:58:11 UTC  CROP  P15 P15_c01.jpg scan_box=1539,1049,1663,1107 size=700x327
2026-12-02 15:58:11 UTC  CROP  P18 P18_c01.jpg scan_box=978,1254,1191,1327 size=700x240
2026-12-02 15:58:11 UTC  CROP  P19 P19_c01.jpg scan_box=217,1305,484,1444 size=700x364
2026-12-02 15:58:11 UTC  CROP  P24 P24_c01.jpg scan_box=1010,1812,1181,1868 size=700x229
2026-12-02 15:58:12 UTC  CROP  P25 P25_c01.jpg scan_box=1142,1772,1407,1832 size=700x158
2026-12-02 15:58:12 UTC  CROP  P27 P27_c01.jpg scan_box=16,839,210,1055 size=629x700
2026-12-02 15:59:20 UTC  READINGS  places=11 letters=11 seen_sha256=251f7ff0f7e0ebac09b51d14817c669d61338ffb78d610420a1047792c4b3462
2026-12-02 16:01:46 UTC  APPLY  places=11 changed=8 page_sha256=b9b5630f470107405d5ef798e4f2d8b41095e6a0889935283a59179866b03f85 answers_sha256=62c89bd5002d99c39019653997a56296fa4b6e253dababc07be0965e7789e606 unknown_commands=0
2026-12-02 16:01:46 UTC  DONE  all conditions hold
```
