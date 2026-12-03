# How the run worked: Q157x1_37_157-1_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_37_157-1_188

Page: cote 157-1, scan 188. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P06 (none (G01 x0.82)).

## The log

```
2026-12-03 15:31:05 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=21
2026-12-03 15:32:31 UTC  CROP  P01 P01_c01.jpg scan_box=236,161,341,239 size=700x520
2026-12-03 15:32:31 UTC  CROP  P02 P02_c01.jpg scan_box=700,141,825,244 size=700x577
2026-12-03 15:32:32 UTC  CROP  P03 P03_c01.jpg scan_box=849,135,940,217 size=700x631
2026-12-03 15:32:32 UTC  CROP  P05 P05_c01.jpg scan_box=233,317,458,383 size=700x205
2026-12-03 15:32:32 UTC  CROP  P07 P07_c01.jpg scan_box=1009,344,1275,463 size=700x313
2026-12-03 15:32:32 UTC  CROP  P08 P08_c01.jpg scan_box=252,616,354,697 size=700x556
2026-12-03 15:32:32 UTC  CROP  P12 P12_c01.jpg scan_box=462,1077,786,1210 size=700x287
2026-12-03 15:32:33 UTC  CROP  P13 P13_c01.jpg scan_box=1434,1060,1670,1149 size=700x264
2026-12-03 15:32:33 UTC  CROP  P15 P15_c01.jpg scan_box=925,1415,1337,1541 size=700x214
2026-12-03 15:32:33 UTC  CROP  P15 P15_c02.jpg scan_box=634,1586,827,1682 size=700x348 on=G05
2026-12-03 15:32:33 UTC  CROP  P15 P15_c03.jpg scan_box=1006,1575,1252,1679 size=700x296 on=G05
2026-12-03 15:32:34 UTC  CROP  P19 P19_c01.jpg scan_box=1177,1965,1276,2041 size=700x537
2026-12-03 15:32:34 UTC  CROP  P22 P22_c01.jpg scan_box=1105,626,1651,842 size=700x277 on=G02
2026-12-03 15:32:34 UTC  CROP  P23 P23_c01.jpg scan_box=17,637,561,1013 size=700x484 on=M01
2026-12-03 15:34:13 UTC  CROP  P23 P23_c02.jpg scan_box=11,1342,579,1906 size=700x695 on=page
2026-12-03 15:35:48 UTC  READINGS  places=13 letters=13 seen_sha256=3f7786b18ba6164f4977d1a603f3ec0a9e15643a0337eea90b4592f09d54f0b3
2026-12-03 15:43:32 UTC  APPLY  places=13 changed=10 page_sha256=b463349b53359b174926cacdca4e33b679de132e69e51b2ffe62aa2474c56b7f answers_sha256=199d6b319f713d1ada3229b3b329a2629f13e7d9f101bb10769a1636878e26fc unknown_commands=0
2026-12-03 15:43:32 UTC  DONE  all conditions hold
2026-12-03 16:05:37 UTC  DONE  all conditions hold
```
