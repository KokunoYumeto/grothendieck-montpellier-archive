# How the run worked: Q80_12_80_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_12_80_069

Page: cote 80, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:42 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=23
2026-12-02 12:56:02 UTC  CROP  P01 P01_c01.jpg scan_box=358,71,521,140 size=700x296
2026-12-02 12:56:02 UTC  CROP  P03 P03_c01.jpg scan_box=917,17,1341,102 size=700x140
2026-12-02 12:56:02 UTC  CROP  P09 P09_c01.jpg scan_box=528,358,829,446 size=700x205
2026-12-02 12:56:02 UTC  CROP  P12 P12_c01.jpg scan_box=1241,413,1536,535 size=700x289 on=page.jpg
2026-12-02 12:56:03 UTC  CROP  P13 P13_c01.jpg scan_box=357,554,425,609 size=700x566
2026-12-02 12:56:03 UTC  CROP  P15 P15_c01.jpg scan_box=508,671,751,759 size=700x253
2026-12-02 12:56:04 UTC  CROP  P17 P17_c01.jpg scan_box=1212,650,1297,742 size=647x700 on=G03
2026-12-02 12:56:04 UTC  CROP  P17 P17_c02.jpg scan_box=1329,660,1540,752 size=700x305 on=G03
2026-12-02 12:56:04 UTC  CROP  P18 P18_c01.jpg scan_box=398,777,707,879 size=700x231
2026-12-02 12:56:05 UTC  CROP  P19 P19_c01.jpg scan_box=749,763,954,869 size=700x362
2026-12-02 12:56:05 UTC  CROP  P20 P20_c01.jpg scan_box=1305,780,1401,863 size=700x605
2026-12-02 12:57:09 UTC  CROP  P03 P03_c02.jpg scan_box=954,17,1168,79 size=700x203
2026-12-02 12:57:10 UTC  CROP  P13 P13_c02.jpg scan_box=350,589,428,626 size=700x332
2026-12-02 12:58:12 UTC  READINGS  places=10 letters=18 seen_sha256=30c7974ae1c8966f06f0d02b54d6fbf3e3122ef99ef55cfc4fea45d550686fd5
2026-12-02 13:02:11 UTC  APPLY  places=10 changed=6 page_sha256=3928373ff7634733b8911da35d3e124bd27552c97df2999829be439d847dbcab answers_sha256=f2ded9aec4a350db75fa34a9175c434650bef431478a49612d48612707b984d2 unknown_commands=0
2026-12-02 13:02:11 UTC  DONE  all conditions hold
2026-12-02 13:29:28 UTC  DONE  all conditions hold
```
