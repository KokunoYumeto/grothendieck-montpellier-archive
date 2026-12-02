# How the run worked: Q142sm_10_147_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142sm_10_147_136

Page: cote 147, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:25:04 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=20
2026-12-02 16:25:17 UTC  CROP  P01 P01_c01.jpg scan_box=1020,284,1176,394 size=700x494
2026-12-02 16:25:17 UTC  CROP  P01 P01_c02.jpg scan_box=295,194,439,299 size=700x510
2026-12-02 16:25:18 UTC  CROP  P04 P04_c01.jpg scan_box=1086,654,1617,749 size=700x125
2026-12-02 16:25:18 UTC  CROP  P05 P05_c01.jpg scan_box=692,735,991,821 size=700x201
2026-12-02 16:25:19 UTC  CROP  P06 P06_c01.jpg scan_box=520,910,1063,1024 size=700x147
2026-12-02 16:25:19 UTC  CROP  P07 P07_c01.jpg scan_box=1113,984,1486,1094 size=700x206
2026-12-02 16:25:19 UTC  CROP  P08 P08_c01.jpg scan_box=302,1153,666,1260 size=700x206
2026-12-02 16:25:20 UTC  CROP  P12 P12_c01.jpg scan_box=648,1721,937,1806 size=700x206
2026-12-02 16:25:20 UTC  CROP  P15 P15_c01.jpg scan_box=361,1974,509,2096 size=700x577
2026-12-02 16:25:21 UTC  CROP  P16 P16_c01.jpg scan_box=1089,1933,1234,2051 size=700x570
2026-12-02 16:25:21 UTC  CROP  P17 P17_c01.jpg scan_box=1344,1915,1520,2044 size=700x513
2026-12-02 16:25:22 UTC  CROP  P19 P19_c01.jpg scan_box=924,2183,1063,2301 size=700x594
2026-12-02 16:25:22 UTC  CROP  P20 P20_c01.jpg scan_box=1244,2192,1374,2292 size=700x538
2026-12-02 16:25:23 UTC  CROP  P21 P21_c01.jpg scan_box=31,804,341,1150 size=627x700 on=G03
2026-12-02 16:25:23 UTC  CROP  P21 P21_c02.jpg scan_box=27,1021,329,1417 size=534x700 on=G03
2026-12-02 16:26:01 UTC  READINGS  places=14 letters=20 seen_sha256=e78a261872988191f6761e21ab61273d77a3ba209ad3a46bb12ed36d91996d65
2026-12-02 16:26:07 UTC  CROP  X01 X01_c01.jpg scan_box=296,184,444,299 size=700x544 on=G01
2026-12-02 16:26:08 UTC  CROP  P19 P19_c02.jpg scan_box=374,2206,712,2309 size=700x213
2026-12-02 16:30:33 UTC  APPLY  places=14 changed=5 page_sha256=11d29f71246aef6497638ede3c8dcdfec3f7c3de076c5fb58d994fa2302c40c4 answers_sha256=e99bd77e59733782e769c89161073fc374d0b946525144823400821250a34c59 unknown_commands=0
2026-12-02 16:30:33 UTC  DONE  all conditions hold
2026-12-02 16:31:27 UTC  DONE  all conditions hold
```
