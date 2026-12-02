# How the run worked: Q10s_09_10_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_09_10_134

Page: cote 10, scan 134. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 3 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:04 UTC  PLACES  places=10 pictures=9 his=0 placed_by_map=23
2026-12-02 15:53:42 UTC  CROP  P02 P02_c01.jpg scan_box=1489,187,1686,251 size=700x227
2026-12-02 15:53:42 UTC  CROP  P05 P05_c01.jpg scan_box=1516,525,1664,603 size=700x369
2026-12-02 15:53:42 UTC  CROP  P06 P06_c01.jpg scan_box=1345,690,1674,752 size=700x132
2026-12-02 15:53:42 UTC  CROP  P07 P07_c01.jpg scan_box=396,827,689,889 size=700x148
2026-12-02 15:53:42 UTC  CROP  P08 P08_c01.jpg scan_box=787,832,897,898 size=700x420 on=G04
2026-12-02 15:53:42 UTC  CROP  P10 P10_c01.jpg scan_box=1188,1013,1454,1087 size=700x195
2026-12-02 15:53:43 UTC  CROP  P11 P11_c01.jpg scan_box=1509,1172,1626,1238 size=700x395
2026-12-02 15:53:43 UTC  CROP  P12 P12_c01.jpg scan_box=763,1256,890,1312 size=700x309
2026-12-02 15:53:43 UTC  CROP  P13 P13_c01.jpg scan_box=1131,1255,1287,1310 size=700x247
2026-12-02 15:53:43 UTC  CROP  P21 P21_c01.jpg scan_box=862,1718,1065,1789 size=700x245 on=G08
2026-12-02 15:53:43 UTC  CROP  P22 P22_c01.jpg scan_box=1215,1748,1315,1805 size=700x399
2026-12-02 15:53:43 UTC  CROP  P23 P23_c01.jpg scan_box=1289,1869,1390,1948 size=700x548
2026-12-02 15:54:36 UTC  READINGS  places=10 letters=11 seen_sha256=1eea906f513129260ae9bc5deb93e5eedcd51af72e0e9e006fbaa7b6a4a151b5
2026-12-02 15:56:59 UTC  APPLY  places=10 changed=5 page_sha256=8c249ae08ac24d2cdc897d1a328a4da37bc0634b4bfdbb4538c937c1f719358d answers_sha256=82537be104e2ff688a40148d7f34eede7eb5283d2f9c84c50defc334c9273b2f unknown_commands=0
2026-12-02 15:56:59 UTC  DONE  all conditions hold
```
