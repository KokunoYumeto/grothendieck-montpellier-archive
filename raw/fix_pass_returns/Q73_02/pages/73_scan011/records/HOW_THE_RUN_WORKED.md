# How the run worked: Q73_02_73_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_02_73_011

Page: cote 73, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:25 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=16
2026-12-02 12:59:48 UTC  CROP  P01 P01_c01.jpg scan_box=665,239,1060,344 size=700x186
2026-12-02 12:59:49 UTC  CROP  P01 P01_c02.jpg scan_box=915,300,1593,401 size=700x104
2026-12-02 12:59:49 UTC  CROP  P04 P04_c01.jpg scan_box=488,645,890,786 size=700x246
2026-12-02 12:59:49 UTC  CROP  P04 P04_c02.jpg scan_box=225,781,769,929 size=700x190
2026-12-02 12:59:49 UTC  CROP  P05 P05_c01.jpg scan_box=355,962,734,1104 size=700x262
2026-12-02 12:59:49 UTC  CROP  P05 P05_c02.jpg scan_box=202,1105,770,1181 size=700x94
2026-12-02 12:59:50 UTC  CROP  P06 P06_c01.jpg scan_box=294,1193,648,1276 size=700x164
2026-12-02 12:59:50 UTC  CROP  P07 P07_c01.jpg scan_box=1094,1408,1407,1546 size=700x309 on=G05
2026-12-02 12:59:50 UTC  CROP  P08 P08_c01.jpg scan_box=1079,1614,1319,1737 size=700x359 on=G05
2026-12-02 12:59:51 UTC  CROP  P10 P10_c01.jpg scan_box=53,1768,654,1913 size=700x169
2026-12-02 12:59:51 UTC  CROP  P10 P10_c02.jpg scan_box=619,1775,1026,1880 size=700x181
2026-12-02 12:59:51 UTC  CROP  P11 P11_c01.jpg scan_box=537,1819,1129,1935 size=700x137
2026-12-02 12:59:51 UTC  CROP  P12 P12_c01.jpg scan_box=313,2047,868,2160 size=700x143
2026-12-02 12:59:52 UTC  CROP  P14 P14_c01.jpg scan_box=1258,2015,1552,2104 size=700x212
2026-12-02 12:59:52 UTC  CROP  P15 P15_c01.jpg scan_box=1243,2064,1459,2153 size=700x288
2026-12-02 12:59:52 UTC  CROP  P18 P18_c01.jpg scan_box=869,1047,1202,1194 size=700x309 on=G04
2026-12-02 12:59:52 UTC  CROP  P18 P18_c02.jpg scan_box=1155,1054,1561,1187 size=700x229 on=G04
2026-12-02 13:01:56 UTC  READINGS  places=12 letters=23 seen_sha256=80cec03ae59d8c24f393cdbbe37acecb8da00b21ad401ad1ea379aaa6c6c09aa
2026-12-02 13:03:18 UTC  CROP  P01 P01_c03.jpg scan_box=1213,312,1422,409 size=700x325
2026-12-02 13:03:19 UTC  CROP  P07 P07_c02.jpg scan_box=405,1364,514,1423 size=700x379
2026-12-02 13:05:32 UTC  APPLY  places=12 changed=10 page_sha256=9b29d4dd53f39d45b9d56ca2620e290fa95b9f56eaffa0ac02d040127a96294a answers_sha256=48d9605394c78524c73972ef2148a4f84fed44b6a6766b043b07f0764d6741c0 unknown_commands=0
2026-12-02 13:05:32 UTC  DONE  all conditions hold
2026-12-02 13:27:10 UTC  DONE  all conditions hold
```
