# How the run worked: Q133_03_133_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_03_133_023

Page: cote 133, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:47:47 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=10
2026-12-02 12:49:39 UTC  CROP  P01 P01_c01.jpg scan_box=796,58,943,158 size=700x476
2026-12-02 12:49:39 UTC  CROP  P01 P01_c02.jpg scan_box=376,173,570,284 size=700x401
2026-12-02 12:49:39 UTC  CROP  P02 P02_c01.jpg scan_box=754,329,1177,412 size=700x137
2026-12-02 12:49:40 UTC  CROP  P03 P03_c01.jpg scan_box=677,419,1051,510 size=700x170
2026-12-02 12:49:40 UTC  CROP  P04 P04_c01.jpg scan_box=534,532,674,631 size=700x495
2026-12-02 12:49:40 UTC  CROP  P05 P05_c01.jpg scan_box=265,698,637,1113 size=627x700
2026-12-02 12:49:40 UTC  CROP  P05 P05_c02.jpg scan_box=894,710,1240,928 size=700x441
2026-12-02 12:49:41 UTC  CROP  P06 P06_c01.jpg scan_box=289,1271,663,1414 size=700x268
2026-12-02 12:49:41 UTC  CROP  P07 P07_c01.jpg scan_box=621,1355,762,1483 size=700x635
2026-12-02 12:49:41 UTC  CROP  P07 P07_c02.jpg scan_box=404,1500,612,1661 size=700x542
2026-12-02 12:49:41 UTC  CROP  P08 P08_c01.jpg scan_box=627,1674,1023,1863 size=700x334
2026-12-02 12:49:41 UTC  CROP  P09 P09_c01.jpg scan_box=778,1975,1301,2112 size=700x183 on=G05
2026-12-02 12:49:42 UTC  CROP  P10 P10_c01.jpg scan_box=243,2127,692,2204 size=700x120
2026-12-02 12:49:42 UTC  CROP  P11 P11_c01.jpg scan_box=1263,278,1665,423 size=700x252 on=G01
2026-12-02 12:49:42 UTC  CROP  P12 P12_c01.jpg scan_box=919,1166,1255,1257 size=700x190 on=G02
2026-12-02 12:51:39 UTC  READINGS  places=12 letters=22 seen_sha256=76b4a5391284e0ab023562dacebe7e1bc23acc65f13b64deab55c4928add6a41
2026-12-02 12:52:52 UTC  CROP  P12 P12_c02.jpg scan_box=1167,1973,1333,2032 size=700x249 on=G04
2026-12-02 12:52:52 UTC  CROP  P08 P08_c02.jpg scan_box=729,1863,1058,1988 size=700x266
2026-12-02 12:54:32 UTC  APPLY  places=12 changed=6 page_sha256=69e571549072c406b934b7266c9005894e8a0daa2db3126b2f8d916e067fee92 answers_sha256=94075471cb69656a2c6af87304dd7df16a7a55430ad56743a547e698a41e8368 unknown_commands=0
2026-12-02 12:54:32 UTC  DONE  all conditions hold
2026-12-02 13:22:22 UTC  DONE  all conditions hold
2026-12-02 13:26:18 UTC  DONE  all conditions hold
```
