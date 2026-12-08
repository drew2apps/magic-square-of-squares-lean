# allclass_table.md: the all-class DM box on rank-one classes (push4_allclass)

Written with Claude (an AI model). Tier D: computed with PARI 2.17.4; nothing here has been read by a person.
All closures are MODULO C0*(tau): an upper bound for C0* is an ESTIMATE (heights.md, review_r3c), certified only
in its archimedean part and only on the 108 rank-1 fibres r <= 40 (push3_certify).

Columns: tau; d = class; n0 = core(d s1 s2); rank = ellrank bounds (all [1,1] here); hhat(B) = smallest canonical
height of a non-torsion point of E_{n0}(Q(i)) (B = generator P0, or the (1+i)-half of P0 when idx = 2);
h(G) = hhat(G_e0(tau)) = hhat(P_tri)/4; 4C0*(brief) = 3.72 h(G) (the brief's estimate, LARGER than needed);
2C0*(est) = the sharp bound of Lemma C with the per-fibre estimate C0(1) = h(G)/2 (+ sign term), C0(i) =
(1/2) log(s1+s2); #cand = number of points gamma B + T (gamma in Z[i] \ 0, T in E[2]) tested exactly against
|X0| = n0 s1/s2 (brief bound / sharp bound); circle = circle points found (deg = degenerate sigma);
status: "closed mod C0*" = no non-degenerate real point of class d on F_tau if C0* is as estimated;
certificate: generator source (push3_search ellrank + ellsaturation 200, BST index bound k <= kmax) + exact box.
viol = the class occurs in one of the 30 both-odd violation survivors (push3_cong).

| tau | d | n0 | rank | idx | hhat(B) | h(G) | 4C0*(brief) | 2C0*(est) | #cand brief/sharp | circle | status | certificate | viol |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2+1i | 7 | 21 | [1,1] | 1 | 1.661 | 1.661 | 6.18 | 2.56 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 2; exact box; arch C0 certified |  |
| 5+4i | 31 | 310 | [1,1] | 1 | 3.784 | 3.784 | 14.08 | 5.43 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 11+4i | 3281 | 7579110 | [1,1] | 1 | 4.955 | 4.955 | 18.43 | 7.23 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box; arch C0 certified |  |
| 11+8i | 27727 | 17384829 | [1,1] | 1 | 5.304 | 5.304 | 19.73 | 7.61 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 11+10i | 47959 | 55392645 | [1,1] | 1 | 5.436 | 5.436 | 20.22 | 7.72 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 13+6i | 23 | 119301 | [1,1] | 1 | 5.355 | 5.355 | 19.92 | 7.80 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 13+10i | 329 | 1475565 | [1,1] | 1 | 11.775 | 5.672 | 21.10 | 8.11 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 17+6i | 457 | 5896671 | [1,1] | 1 | 5.825 | 5.825 | 21.67 | 8.45 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 29+12i | 1393 | 168940254 | [1,1] | 1 | 6.893 | 6.893 | 25.64 | 10.00 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 29+18i | 7 | 104951 | [1,1] | 1 | 10.389 | 7.145 | 26.58 | 10.25 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box; arch C0 certified |  |
| 30+29i | 1799 | 46171335 | [1,1] | 1 | 7.477 | 7.477 | 27.81 | 10.59 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box; arch C0 certified |  |
| 32+21i | 47 | 575421 | [1,1] | 1 | 14.173 | 7.376 | 27.44 | 10.56 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box; arch C0 certified |  |
| 33+10i | 119 | 19419015 | [1,1] | 1 | 7.963 | 7.147 | 26.59 | 10.29 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 36+35i | 31 | 154070 | [1,1] | 1 | 13.839 | 7.845 | 29.18 | 11.10 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 37+14i | 137 | 41621559 | [1,1] | 1 | 7.381 | 7.381 | 27.46 | 10.67 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box; arch C0 certified |  |
| 39+8i | 17 | 965991 | [1,1] | 1 | 34.442 | 7.455 | 27.73 | 10.67 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box; arch C0 certified |  |
| 41+36i | 799 | 25224430 | [1,1] | 1 | 9.686 | 8.047 | 29.94 | 11.43 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 44+13i | 623 | 314840526 | [1,1] | 1 | 7.918 | 7.721 | 28.72 | 11.10 | 32/16 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box |  |
| 49+16i | 79 | 338910 | [1,1] | 1 | 9.807 | 7.940 | 29.54 | 11.43 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 52+33i | 1 | 1385670 | [1,1] | 1 | 7.604 | 8.326 | 30.97 | 11.92 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 55+52i | 1 | 459030 | [1,1] | 1 | 9.718 | 8.677 | 32.28 | 12.29 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 64+25i | 1 | 6942 | [1,1] | 1 | 11.795 | 8.477 | 31.54 | 12.22 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 70+11i | 71 | 1612765 | [1,1] | 1 | 16.033 | 8.604 | 32.01 | 12.27 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 72+11i | 1633 | 90946669 | [1,1] | 1 | 8.659 | 8.659 | 32.21 | 12.35 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 73+2i | 41 | 637509 | [1,1] | 1 | 21.282 | 8.605 | 32.01 | 12.19 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 74+33i | 73 | 391026471 | [1,1] | 2 | 15.954 | 8.812 | 32.78 | 12.69 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 76+51i | 161 | 39626286 | [1,1] | 1 | 10.416 | 9.120 | 33.93 | 13.02 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 80+37i | 1 | 206830 | [1,1] | 1 | 30.671 | 8.991 | 33.45 | 12.94 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 80+71i | 1679 | 180005590 | [1,1] | 1 | 12.600 | 9.390 | 34.93 | 13.32 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 81+26i | 439 | 33585695 | [1,1] | 2 | 16.755 | 8.945 | 33.28 | 12.85 | 16/0 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 2; exact box |  |
| 83+10i | 119 | 335274765 | [1,1] | 1 | 9.161 | 8.926 | 33.20 | 12.71 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 85+52i | 4319 | 43152899790 | [1,1] | 1 | 21.467 | 9.286 | 34.55 | 13.28 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 86+41i | 119 | 133221095 | [1,1] | 1 | 18.947 | 9.154 | 34.05 | 13.16 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 88+65i | 1 | 279565 | [1,1] | 1 | 16.336 | 9.472 | 35.24 | 13.50 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 89+76i | 1 | 7254390 | [1,1] | 1 | 18.015 | 9.581 | 35.64 | 13.61 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 95+2i | 119 | 101982405 | [1,1] | 1 | 7.872 | 9.126 | 33.95 | 12.92 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 95+48i | 511 | 1957625670 | [1,1] | 1 | 6.987 | 9.389 | 34.93 | 13.48 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 99+4i | 161 | 34658470 | [1,1] | 1 | 8.621 | 9.225 | 34.32 | 13.08 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 103+52i | 1 | 21169590 | [1,1] | 1 | 8.063 | 9.551 | 35.53 | 13.71 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 104+29i | 1 | 150423 | [1,1] | 1 | 14.716 | 9.438 | 35.11 | 13.52 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 104+101i | 1 | 807495 | [1,1] | 2 | 22.587 | 9.966 | 37.07 | 14.10 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 107+52i | 1 | 24328590 | [1,1] | 1 | 59.259 | 9.603 | 35.72 | 13.79 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 107+64i | 97 | 16959286 | [1,1] | 1 | 51.607 | 9.733 | 36.21 | 13.92 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 108+95i | 1 | 1504230 | [1,1] | 1 | 8.848 | 9.985 | 37.15 | 14.17 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 116+65i | 1 | 34800870 | [1,1] | 1 | 15.982 | 9.854 | 36.66 | 14.11 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 117+88i | 1 | 850135 | [1,1] | 2 | 6.611 | 10.053 | 37.40 | 14.31 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 119+24i | 1 | 4849845 | [1,1] | 1 | 8.178 | 9.685 | 36.03 | 13.83 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 120+23i | 1 | 4785495 | [1,1] | 1 | 9.237 | 9.698 | 36.08 | 13.84 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 124+91i | 1 | 40029990 | [1,1] | 1 | 16.776 | 10.154 | 37.77 | 14.46 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 125+46i | 41 | 7077215 | [1,1] | 1 | 35.929 | 9.816 | 36.52 | 14.10 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 125+52i | 79 | 132698670 | [1,1] | 1 | 9.818 | 9.818 | 36.52 | 14.13 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 128+83i | 161 | 14097965 | [1,1] | 1 | 50.120 | 10.141 | 37.73 | 14.48 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 130+9i | 391 | 3532685 | [1,1] | 1 | 13.704 | 9.791 | 36.42 | 13.90 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 132+37i | 1 | 231990 | [1,1] | 1 | 5.202 | 9.915 | 36.88 | 14.20 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 132+65i | 1 | 56623710 | [1,1] | 1 | 17.222 | 10.031 | 37.32 | 14.39 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 133+64i | 47 | 169939686 | [1,1] | 1 | 18.446 | 10.032 | 37.32 | 14.40 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 134+3i | 7 | 25251429 | [1,1] | 1 | 55.227 | 9.815 | 36.51 | 13.90 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 136+65i | 1 | 15769455 | [1,1] | 2 | 14.053 | 10.072 | 37.47 | 14.46 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 138+35i | 41 | 1764348285 | [1,1] | 1 | 38.935 | 9.998 | 37.19 | 14.30 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 140+3i | 1 | 4114110 | [1,1] | 1 | 15.571 | 9.902 | 36.84 | 14.02 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 140+127i | 1 | 30857190 | [1,1] | 1 | 14.263 | 10.522 | 39.14 | 14.92 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 141+64i | 31 | 137992470 | [1,1] | 1 | 15.078 | 10.112 | 37.62 | 14.53 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 141+76i | 1 | 75574590 | [1,1] | 1 | 20.388 | 10.220 | 38.02 | 14.64 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 142+81i | 553 | 534094589 | [1,1] | 1 | 21.274 | 10.269 | 38.20 | 14.69 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 147+4i | 17 | 2202486 | [1,1] | 1 | 7.495 | 10.005 | 37.22 | 14.17 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 148+9i | 2737 | 4419986774 | [1,1] | 1 | 28.082 | 10.044 | 37.36 | 14.25 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 148+117i | 1 | 7902830 | [1,1] | 1 | 38.412 | 10.553 | 39.26 | 15.00 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 149+60i | 721 | 59948604870 | [1,1] | 1 | 10.167 | 10.167 | 37.82 | 14.62 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 149+136i | 1 | 9384765 | [1,1] | 1 | 17.029 | 10.650 | 39.62 | 15.09 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 151+146i | 119 | 216436605 | [1,1] | 1 | 9.777 | 10.709 | 39.84 | 15.16 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 156+95i | 1 | 113454510 | [1,1] | 1 | 53.189 | 10.498 | 39.05 | 15.00 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 157+80i | 31 | 888178830 | [1,1] | 1 | 9.084 | 10.399 | 38.69 | 14.90 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 159+16i | 1 | 318318 | [1,1] | 1 | 12.560 | 10.214 | 38.00 | 14.51 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 160+143i | 1 | 3682965 | [1,1] | 1 | 13.889 | 10.781 | 40.10 | 15.29 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 163+150i | 329 | 654624789 | [1,1] | 1 | 19.602 | 10.834 | 40.30 | 15.35 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 166+27i | 7 | 46759461 | [1,1] | 1 | 6.028 | 10.334 | 38.44 | 14.72 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 167+108i | 31 | 20159238 | [1,1] | 1 | 51.303 | 10.672 | 39.70 | 15.23 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 171+134i | 41 | 588998005 | [1,1] | 1 | 42.087 | 10.836 | 40.31 | 15.41 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 172+75i | 1 | 6181422 | [1,1] | 1 | 21.528 | 10.485 | 39.00 | 15.06 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 176+25i | 799 | 533509878 | [1,1] | 1 | 25.168 | 10.441 | 38.84 | 14.86 | 16/0 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 2; exact box |  |
| 179+104i | 1 | 1975623 | [1,1] | 1 | 24.670 | 10.744 | 39.97 | 15.36 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 180+37i | 1 | 11481470 | [1,1] | 1 | 15.004 | 10.514 | 39.11 | 15.00 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 181+166i | 119 | 9305171085 | [1,1] | 1 | 48.725 | 11.042 | 41.08 | 15.65 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 184+117i | 17 | 102508861 | [1,1] | 1 | 10.828 | 10.855 | 40.38 | 15.49 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 188+7i | 1 | 23224110 | [1,1] | 1 | 40.372 | 10.505 | 39.08 | 14.88 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 189+136i | 1 | 245973 | [1,1] | 1 | 15.889 | 10.985 | 40.86 | 15.64 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 189+176i | 1 | 2192190 | [1,1] | 1 | 4.626 | 11.137 | 41.43 | 15.78 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 192+107i | 1 | 16316430 | [1,1] | 1 | 15.483 | 10.858 | 40.39 | 15.53 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 194+171i | 119 | 1841166215 | [1,1] | 1 | 34.979 | 11.158 | 41.51 | 15.82 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 195+148i | 1 | 4747470 | [1,1] | 1 | 4.881 | 11.080 | 41.22 | 15.76 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 196+129i | 1 | 224718 | [1,1] | 1 | 17.640 | 11.003 | 40.93 | 15.69 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 196+169i | 1 | 2190 | [1,1] | 1 | 5.897 | 11.166 | 41.54 | 15.84 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 200+97i | 161 | 53082183 | [1,1] | 1 | 42.606 | 10.853 | 40.37 | 15.56 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 203+148i | 1 | 32222190 | [1,1] | 1 | 8.272 | 11.136 | 41.42 | 15.85 | 80/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 205+192i | 1 | 6348030 | [1,1] | 1 | 21.485 | 11.303 | 42.05 | 16.01 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 207+2i | 119 | 117266765 | [1,1] | 1 | 24.215 | 10.674 | 39.71 | 15.10 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 208+77i | 1 | 74744670 | [1,1] | 1 | 12.489 | 10.835 | 40.30 | 15.55 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 208+201i | 17 | 254354646 | [1,1] | 1 | 36.781 | 11.349 | 42.22 | 16.06 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 209+156i | 1 | 315362190 | [1,1] | 1 | 13.295 | 11.208 | 41.69 | 15.95 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 212+173i | 1 | 275345070 | [1,1] | 1 | 48.652 | 11.290 | 42.00 | 16.04 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 216+65i | 1 | 8274045 | [1,1] | 1 | 25.120 | 10.904 | 40.56 | 15.60 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 220+27i | 1 | 15731430 | [1,1] | 1 | 21.746 | 10.877 | 40.46 | 15.47 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 220+183i | 1 | 300158430 | [1,1] | 1 | 20.495 | 11.376 | 42.32 | 16.15 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 221+24i | 1 | 653055 | [1,1] | 2 | 4.871 | 10.878 | 40.47 | 15.46 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 221+124i | 1 | 458537430 | [1,1] | 1 | 49.436 | 11.143 | 41.45 | 15.93 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 224+221i | 1 | 2065245 | [1,1] | 1 | 15.536 | 11.509 | 42.81 | 16.28 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 227+208i | 1 | 48780030 | [1,1] | 1 | 26.785 | 11.494 | 42.76 | 16.29 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 229+44i | 1 | 254444190 | [1,1] | 1 | 23.682 | 10.990 | 40.88 | 15.67 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 229+200i | 1 | 2848989 | [1,1] | 1 | 37.634 | 11.484 | 42.72 | 16.29 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 230+11i | 119 | 7945086765 | [1,1] | 1 | 24.309 | 10.916 | 40.61 | 15.47 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 230+131i | 119 | 19720085 | [1,1] | 1 | 19.119 | 11.233 | 41.79 | 16.06 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 232+103i | 161 | 20782396005 | [1,1] | 1 | 38.713 | 11.095 | 41.27 | 15.92 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 236+25i | 1631 | 1177650502 | [1,1] | 1 | 65.425 | 11.007 | 40.95 | 15.64 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 236+219i | 1 | 199887870 | [1,1] | 1 | 24.167 | 11.579 | 43.08 | 16.40 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 237+20i | 37679 | 4980128757870 | [1,1] | 1 | 39.173 | 11.002 | 40.93 | 15.62 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 240+41i | 31 | 2132191470 | [1,1] | 1 | 31.626 | 11.075 | 41.20 | 15.77 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 243+160i | 1 | 501735 | [1,1] | 1 | 4.656 | 11.433 | 42.53 | 16.30 | 112/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 245+236i | 1 | 283790 | [1,1] | 1 | 26.128 | 11.675 | 43.43 | 16.53 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 248+207i | 1 | 13301015 | [1,1] | 1 | 15.491 | 11.617 | 43.22 | 16.49 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 248+237i | 161 | 6310595445 | [1,1] | 1 | 17.496 | 11.695 | 43.51 | 16.56 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 251+160i | 1 | 46938255 | [1,1] | 1 | 40.677 | 11.478 | 42.70 | 16.37 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 253+86i | 7 | 4311249789 | [1,1] | 1 | 49.565 | 11.225 | 41.76 | 16.08 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 256+165i | 1 | 12642630 | [1,1] | 1 | 7.869 | 11.524 | 42.87 | 16.44 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 256+169i | 1 | 2958 | [1,1] | 1 | 11.118 | 11.539 | 42.92 | 16.45 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 260+73i | 1 | 65661310 | [1,1] | 1 | 15.696 | 11.271 | 41.93 | 16.11 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 260+77i | 1 | 617326710 | [1,1] | 1 | 25.954 | 11.274 | 41.94 | 16.13 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 260+113i | 1 | 16438110 | [1,1] | 1 | 5.700 | 11.309 | 42.07 | 16.23 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 260+197i | 1 | 81926390 | [1,1] | 1 | 51.570 | 11.654 | 43.35 | 16.57 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 260+217i | 1 | 64290590 | [1,1] | 1 | 15.540 | 11.712 | 43.57 | 16.63 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 264+25i | 161 | 1269807 | [1,1] | 1 | 41.035 | 11.225 | 41.76 | 15.94 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 265+186i | 119 | 104491127895 | [1,1] | 1 | 13.246 | 11.646 | 43.32 | 16.58 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 269+264i | 1 | 23657205 | [1,1] | 1 | 23.832 | 11.872 | 44.17 | 16.80 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 270+71i | 119 | 8600110365 | [1,1] | 1 | 50.046 | 11.342 | 42.19 | 16.20 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 273+188i | 1 | 1005565470 | [1,1] | 1 | 8.904 | 11.693 | 43.50 | 16.66 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 276+29i | 1 | 301490670 | [1,1] | 1 | 56.464 | 11.320 | 42.11 | 16.08 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 276+185i | 1 | 1071009030 | [1,1] | 1 | 33.045 | 11.699 | 43.52 | 16.67 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 276+205i | 1 | 966131790 | [1,1] | 1 | 25.960 | 11.761 | 43.75 | 16.73 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 276+221i | 1 | 833662830 | [1,1] | 1 | 7.498 | 11.807 | 43.92 | 16.77 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 278+43i | 119 | 53654124405 | [1,1] | 1 | 25.999 | 11.362 | 42.26 | 16.17 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 279+110i | 14329 | 9503637605 | [1,1] | 1 | 15.107 | 11.422 | 42.49 | 16.39 | 32/16 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box |  |
| 282+247i | 199 | 242570055 | [1,1] | 1 | 11.577 | 11.902 | 44.28 | 16.88 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 283+234i | 23 | 43746989 | [1,1] | 1 | 65.773 | 11.876 | 44.18 | 16.86 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 4; exact box |  |
| 284+67i | 17 | 1368788694 | [1,1] | 1 | 42.275 | 11.436 | 42.54 | 16.32 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 284+195i | 1 | 1180452390 | [1,1] | 1 | 10.401 | 11.770 | 43.79 | 16.77 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 288+115i | 1 | 8017685 | [1,1] | 1 | 52.163 | 11.485 | 42.72 | 16.48 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 288+275i | 1 | 80509 | [1,1] | 1 | 30.703 | 11.994 | 44.62 | 16.98 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 292+33i | 1 | 16222206 | [1,1] | 1 | 11.743 | 11.437 | 42.55 | 16.25 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 292+253i | 1 | 785117190 | [1,1] | 1 | 37.011 | 11.966 | 44.51 | 16.97 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 295+68i | 161 | 1099699230 | [1,1] | 1 | 33.287 | 11.510 | 42.82 | 16.42 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 299+4i | 1 | 53452230 | [1,1] | 1 | 10.969 | 11.413 | 42.46 | 16.15 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 299+20i | 1 | 29568110 | [1,1] | 1 | 34.469 | 11.455 | 42.61 | 16.25 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 299+36i | 1 | 52686790 | [1,1] | 1 | 13.521 | 11.489 | 42.74 | 16.33 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 299+168i | 17 | 6530216511 | [1,1] | 1 | 28.610 | 11.749 | 43.71 | 16.79 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 301+186i | 41 | 64277666565 | [1,1] | 1 | 24.770 | 11.822 | 43.98 | 16.87 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 305+176i | 1 | 416348790 | [1,1] | 1 | 10.073 | 11.805 | 43.92 | 16.86 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 310+57i | 119 | 97620291615 | [1,1] | 1 | 22.484 | 11.593 | 43.12 | 16.51 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 311+40i | 79 | 1298348805 | [1,1] | 1 | 11.622 | 11.572 | 43.05 | 16.45 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 311+118i | 23 | 34942569519 | [1,1] | 1 | 20.592 | 11.639 | 43.30 | 16.69 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 312+103i | 1 | 348414495 | [1,1] | 1 | 10.875 | 11.643 | 43.31 | 16.67 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 312+173i | 1 | 454849005 | [1,1] | 1 | 28.264 | 11.826 | 43.99 | 16.90 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 313+222i | 391 | 661362015405 | [1,1] | 1 | 49.461 | 11.985 | 44.58 | 17.06 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 313+270i | 119 | 14006175645 | [1,1] | 1 | 11.503 | 12.102 | 45.02 | 17.17 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 317+252i | 1 | 164139430 | [1,1] | 1 | 29.334 | 12.079 | 44.94 | 17.16 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 319+64i | 161 | 10031953470 | [1,1] | 1 | 18.323 | 11.656 | 43.36 | 16.61 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 320+57i | 1 | 56516070 | [1,1] | 1 | 30.559 | 11.654 | 43.35 | 16.60 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 320+161i | 1 | 123131190 | [1,1] | 1 | 14.643 | 11.816 | 43.95 | 16.91 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 320+307i | 4991 | 124892637870 | [1,1] | 1 | 30.247 | 12.207 | 45.41 | 17.28 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 321+208i | 287 | 270669126 | [1,1] | 1 | 28.524 | 11.980 | 44.56 | 17.08 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 323+232i | 1 | 473080335 | [1,1] | 1 | 12.413 | 12.055 | 44.85 | 17.16 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 323+260i | 1 | 171361190 | [1,1] | 1 | 13.450 | 12.124 | 45.10 | 17.22 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 325+136i | 1 | 2139501 | [1,1] | 1 | 16.555 | 11.732 | 43.64 | 16.84 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 325+192i | 1 | 5363358 | [1,1] | 1 | 28.113 | 11.947 | 44.44 | 17.06 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 325+252i | 1 | 7666022 | [1,1] | 1 | 43.080 | 12.114 | 45.06 | 17.22 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 329+66i | 41 | 46243057245 | [1,1] | 1 | 30.221 | 11.718 | 43.59 | 16.70 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 331+20i | 1 | 40146990 | [1,1] | 1 | 21.739 | 11.654 | 43.35 | 16.52 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 331+114i | 1241 | 2260967792055 | [1,1] | 1 | 36.973 | 11.763 | 43.76 | 16.84 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 331+294i | 41 | 1506381 | [1,1] | 1 | 22.748 | 12.231 | 45.50 | 17.34 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 332+299i | 497 | 513663804654 | [1,1] | 1 | 62.319 | 12.245 | 45.55 | 17.35 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 333+200i | 1 | 2622893 | [1,1] | 1 | 17.045 | 12.006 | 44.66 | 17.14 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 335+328i | 1 | 63744135 | [1,1] | 1 | 24.774 | 12.310 | 45.79 | 17.42 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 337+162i | 41 | 48262781 | [1,1] | 1 | 12.554 | 11.891 | 44.23 | 17.03 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 338+41i | 23 | 11794101 | [1,1] | 1 | 50.524 | 11.735 | 43.65 | 16.68 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 338+151i | 217 | 2996312781 | [1,1] | 1 | 42.267 | 11.851 | 44.09 | 16.99 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 340+297i | 1 | 3135990 | [1,1] | 1 | 7.560 | 12.275 | 45.66 | 17.41 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 341+156i | 1 | 2445553110 | [1,1] | 1 | 20.018 | 11.884 | 44.21 | 17.03 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 343+222i | 41 | 17999205 | [1,1] | 1 | 42.512 | 12.112 | 45.05 | 17.27 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 344+195i | 1 | 13743015 | [1,1] | 1 | 16.959 | 12.035 | 44.77 | 17.19 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 346+171i | 89 | 1058713117 | [1,1] | 1 | 62.500 | 11.961 | 44.49 | 17.12 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 346+329i | 89 | 258346263 | [1,1] | 1 | 11.136 | 12.358 | 45.97 | 17.50 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 347+312i | 1 | 312138645 | [1,1] | 1 | 19.233 | 12.332 | 45.88 | 17.48 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 351+64i | 1 | 9290190 | [1,1] | 1 | 5.887 | 11.840 | 44.05 | 16.86 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 351+136i | 1 | 69419415 | [1,1] | 1 | 36.997 | 11.881 | 44.20 | 17.03 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 351+164i | 1 | 307983390 | [1,1] | 1 | 13.225 | 11.955 | 44.47 | 17.12 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 351+296i | 511 | 26239418205 | [1,1] | 1 | 56.314 | 12.318 | 45.82 | 17.48 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 352+27i | 1 | 162591 | [1,1] | 1 | 6.765 | 11.788 | 43.85 | 16.73 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 352+105i | 1 | 130375245 | [1,1] | 1 | 48.379 | 11.880 | 44.19 | 16.98 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 356+169i | 1 | 699006 | [1,1] | 1 | 23.339 | 11.993 | 44.61 | 17.17 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 356+265i | 1 | 296180430 | [1,1] | 1 | 39.648 | 12.272 | 45.65 | 17.45 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 359+44i | 79 | 8800701910 | [1,1] | 1 | 57.458 | 11.856 | 44.10 | 16.85 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 359+164i | 1 | 3002234430 | [1,1] | 1 | 33.393 | 11.986 | 44.59 | 17.17 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 363+230i | 1241 | 33767368005 | [1,1] | 1 | 7.189 | 12.212 | 45.43 | 17.41 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 364+67i | 17 | 2948399454 | [1,1] | 1 | 49.712 | 11.914 | 44.32 | 16.97 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 364+71i | 1 | 1646973510 | [1,1] | 1 | 42.111 | 11.918 | 44.34 | 16.98 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 364+223i | 17 | 57106084854 | [1,1] | 1 | 62.071 | 12.196 | 45.37 | 17.40 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 364+291i | 1 | 2532378030 | [1,1] | 1 | 16.522 | 12.359 | 45.98 | 17.56 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 364+335i | 1 | 1235922870 | [1,1] | 1 | 18.971 | 12.441 | 46.28 | 17.63 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 364+339i | 1 | 43373694 | [1,1] | 1 | 58.434 | 12.448 | 46.31 | 17.63 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 368+35i | 1 | 24006710 | [1,1] | 1 | 6.928 | 11.889 | 44.23 | 16.88 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 368+87i | 1 | 511675710 | [1,1] | 1 | 10.685 | 11.954 | 44.47 | 17.06 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 372+367i | 1679 | 423490963110 | [1,1] | 1 | 44.800 | 12.524 | 46.59 | 17.72 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 373+154i | 137 | 454124417901 | [1,1] | 1 | 12.002 | 12.002 | 44.65 | 17.22 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box |  |
| 375+14i | 41 | 1674645 | [1,1] | 1 | 10.469 | 11.886 | 44.21 | 16.84 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 377+108i | 1 | 295111830 | [1,1] | 1 | 35.952 | 12.015 | 44.70 | 17.17 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 377+168i | 1 | 901785885 | [1,1] | 1 | 40.388 | 12.068 | 44.89 | 17.30 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 377+368i | 1 | 12919790 | [1,1] | 1 | 61.882 | 12.544 | 46.67 | 17.75 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 4; exact box |  |
| 380+319i | 161 | 416080316190 | [1,1] | 1 | 70.457 | 12.474 | 46.40 | 17.70 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 383+20i | 1 | 4630470 | [1,1] | 1 | 24.231 | 11.939 | 44.41 | 16.92 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 387+380i | 79 | 3465313670 | [1,1] | 1 | 48.988 | 12.600 | 46.87 | 17.83 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 393+172i | 1 | 4220187270 | [1,1] | 1 | 28.326 | 12.140 | 45.16 | 17.40 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 395+356i | 1 | 2059309590 | [1,1] | 1 | 14.870 | 12.593 | 46.85 | 17.85 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 400+39i | 79 | 2705118 | [1,1] | 1 | 23.672 | 12.057 | 44.85 | 17.12 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 400+289i | 1 | 152958 | [1,1] | 1 | 40.733 | 12.487 | 46.45 | 17.77 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 401+156i | 1 | 87109230 | [1,1] | 1 | 31.853 | 12.147 | 45.19 | 17.41 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 401+284i | 1 | 507068510 | [1,1] | 1 | 18.447 | 12.479 | 46.42 | 17.76 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 403+356i | 17 | 43502438694 | [1,1] | 1 | 40.190 | 12.621 | 46.95 | 17.89 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 404+261i | 1 | 557066510 | [1,1] | 1 | 69.466 | 12.438 | 46.27 | 17.73 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 405+344i | 3281 | 32229705935 | [1,1] | 1 | 14.004 | 12.608 | 46.90 | 17.89 | 32/16 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box |  |
| 407+100i | 1 | 749694 | [1,1] | 1 | 20.620 | 12.159 | 45.23 | 17.35 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 409+124i | 1 | 3852006990 | [1,1] | 1 | 9.694 | 12.181 | 45.31 | 17.41 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 412+195i | 1 | 5291152230 | [1,1] | 1 | 26.110 | 12.283 | 45.69 | 17.59 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 414+191i | 119 | 582885205 | [1,1] | 1 | 10.202 | 12.277 | 45.67 | 17.58 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 415+236i | 799 | 4559433678870 | [1,1] | 1 | 11.694 | 12.412 | 46.17 | 17.72 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 416+79i | 1 | 19035445 | [1,1] | 1 | 16.840 | 12.183 | 45.32 | 17.35 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 416+175i | 1 | 12961221 | [1,1] | 2 | 16.391 | 12.229 | 45.49 | 17.54 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 421+206i | 281 | 1642599329415 | [1,1] | 1 | 19.118 | 12.347 | 45.93 | 17.67 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 425+156i | 1 | 207239214 | [1,1] | 1 | 49.879 | 12.264 | 45.62 | 17.56 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 425+416i | 1 | 221 | [1,1] | 1 | 2.692 | 12.786 | 47.56 | 18.09 | 224/80 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 431+48i | 47 | 22297730694 | [1,1] | 1 | 21.109 | 12.215 | 45.44 | 17.35 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 431+208i | 17 | 3016218166 | [1,1] | 1 | 43.282 | 12.385 | 46.07 | 17.73 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 432+247i | 1 | 186161430 | [1,1] | 1 | 10.491 | 12.496 | 46.48 | 17.84 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 435+208i | 1 | 1650818910 | [1,1] | 1 | 14.134 | 12.398 | 46.12 | 17.75 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 436+355i | 31 | 1897680190 | [1,1] | 1 | 32.919 | 12.731 | 47.36 | 18.08 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 436+363i | 223 | 8506526334 | [1,1] | 1 | 41.058 | 12.744 | 47.41 | 18.09 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 436+429i | 1 | 566275710 | [1,1] | 1 | 30.547 | 12.840 | 47.76 | 18.16 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 439+260i | 1 | 7140655470 | [1,1] | 1 | 65.023 | 12.550 | 46.69 | 17.91 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 440+141i | 1 | 1347190845 | [1,1] | 1 | 9.528 | 12.330 | 45.87 | 17.63 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 440+197i | 1 | 422565 | [1,1] | 1 | 19.970 | 12.380 | 46.05 | 17.74 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 440+271i | 1 | 1177495 | [1,1] | 2 | 19.229 | 12.579 | 46.79 | 17.94 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 445+348i | 1 | 5955993030 | [1,1] | 1 | 9.012 | 12.748 | 47.42 | 18.11 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 448+341i | 47 | 18942663894 | [1,1] | 1 | 51.638 | 12.745 | 47.41 | 18.12 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 453+28i | 1 | 51858534 | [1,1] | 1 | 9.450 | 12.282 | 45.69 | 17.41 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 455+344i | 1 | 1735200285 | [1,1] | 1 | 13.735 | 12.772 | 47.51 | 18.16 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 456+235i | 1 | 2045563845 | [1,1] | 1 | 50.617 | 12.539 | 46.65 | 17.93 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 457+292i | 799 | 6588424857630 | [1,1] | 1 | 29.735 | 12.677 | 47.16 | 18.07 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 457+312i | 1 | 1987353615 | [1,1] | 1 | 65.763 | 12.718 | 47.31 | 18.11 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 460+31i | 1 | 1501856070 | [1,1] | 1 | 22.137 | 12.317 | 45.82 | 17.47 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 460+307i | 1 | 920683790 | [1,1] | 1 | 10.705 | 12.717 | 47.31 | 18.11 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 460+359i | 1 | 758900870 | [1,1] | 1 | 37.460 | 12.813 | 47.66 | 18.20 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 463+320i | 1 | 57601830 | [1,1] | 1 | 56.885 | 12.752 | 47.44 | 18.15 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 464+121i | 1 | 26390 | [1,1] | 2 | 3.870 | 12.425 | 46.22 | 17.73 | 144/48 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 464+361i | 161 | 31739862 | [1,1] | 1 | 27.524 | 12.828 | 47.72 | 18.23 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 467+208i | 1 | 9434334 | [1,1] | 1 | 6.013 | 12.496 | 46.48 | 17.90 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 469+276i | 31 | 288487635870 | [1,1] | 1 | 25.575 | 12.678 | 47.16 | 18.09 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 469+456i | 1 | 12858573 | [1,1] | 1 | 7.140 | 12.979 | 48.28 | 18.37 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 472+65i | 1 | 838173765 | [1,1] | 1 | 23.783 | 12.412 | 46.17 | 17.65 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 473+252i | 1 | 42440398 | [1,1] | 1 | 47.775 | 12.633 | 46.99 | 18.05 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 475+416i | 1 | 160303 | [1,1] | 1 | 5.485 | 12.945 | 48.16 | 18.35 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 476+395i | 1 | 81882710 | [1,1] | 1 | 65.507 | 12.918 | 48.05 | 18.33 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 477+152i | 1 | 8234239 | [1,1] | 2 | 6.317 | 12.491 | 46.47 | 17.86 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 480+1i | 511 | 1766008335 | [1,1] | 2 | 9.681 | 12.349 | 45.94 | 17.47 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 481+44i | 1 | 97111014 | [1,1] | 1 | 5.544 | 12.422 | 46.21 | 17.63 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 481+124i | 1 | 53232270 | [1,1] | 1 | 5.294 | 12.496 | 46.48 | 17.83 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 481+480i | 1 | 7215 | [1,1] | 2 | 3.638 | 13.044 | 48.52 | 18.45 | 176/80 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 484+361i | 1 | 1230 | [1,1] | 1 | 4.820 | 12.887 | 47.94 | 18.32 | 112/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 484+445i | 1 | 32245590 | [1,1] | 1 | 23.556 | 13.011 | 48.40 | 18.43 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 485+16i | 31 | 7065517830 | [1,1] | 1 | 50.610 | 12.397 | 46.12 | 17.56 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 485+364i | 1 | 74941230 | [1,1] | 1 | 60.035 | 12.895 | 47.97 | 18.33 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 488+215i | 1 | 2517017685 | [1,1] | 1 | 29.076 | 12.577 | 46.79 | 18.02 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 489+460i | 1 | 3095286870 | [1,1] | 1 | 11.973 | 13.044 | 48.52 | 18.47 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 491+224i | 1 | 656140485 | [1,1] | 1 | 12.091 | 12.611 | 46.91 | 18.06 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 493+428i | 1 | 6315877230 | [1,1] | 1 | 19.283 | 13.014 | 48.41 | 18.46 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 495+404i | 1 | 908897990 | [1,1] | 1 | 37.809 | 12.986 | 48.31 | 18.44 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 496+455i | 1 | 1099936110 | [1,1] | 1 | 33.754 | 13.058 | 48.58 | 18.50 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 500+149i | 1 | 37713390 | [1,1] | 1 | 18.261 | 12.582 | 46.80 | 17.98 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 500+321i | 161 | 75949880790 | [1,1] | 1 | 52.993 | 12.860 | 47.84 | 18.33 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 500+357i | 1 | 437507070 | [1,1] | 1 | 6.818 | 12.926 | 48.08 | 18.39 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 500+449i | 1 | 217311510 | [1,1] | 1 | 27.594 | 13.062 | 48.59 | 18.51 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 505+232i | 1 | 2946588645 | [1,1] | 1 | 55.421 | 12.672 | 47.14 | 18.14 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 512+205i | 31 | 1398856245 | [1,1] | 1 | 43.357 | 12.636 | 47.01 | 18.11 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 512+237i | 31 | 60531933 | [1,1] | 1 | 49.268 | 12.704 | 47.26 | 18.19 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 512+299i | 17 | 878052669 | [1,1] | 1 | 63.952 | 12.849 | 47.80 | 18.33 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 516+13i | 17 | 28680054 | [1,1] | 1 | 41.877 | 12.514 | 46.55 | 17.72 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 516+121i | 1 | 1324830 | [1,1] | 1 | 23.233 | 12.630 | 46.98 | 18.01 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 520+43i | 1 | 83400005 | [1,1] | 1 | 54.446 | 12.573 | 46.77 | 17.84 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 520+187i | 1 | 317962645 | [1,1] | 2 | 8.008 | 12.667 | 47.12 | 18.13 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 520+323i | 1 | 3486660645 | [1,1] | 1 | 50.012 | 12.918 | 48.06 | 18.42 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 527+208i | 1 | 65564070 | [1,1] | 1 | 17.616 | 12.694 | 47.22 | 18.19 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 528+437i | 1 | 2532760230 | [1,1] | 1 | 13.156 | 13.124 | 48.82 | 18.63 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 529+324i | 31 | 10841630 | [1,1] | 1 | 10.442 | 12.944 | 48.15 | 18.46 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 529+360i | 1 | 4445 | [1,1] | 1 | 38.307 | 13.009 | 48.39 | 18.52 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 4; exact box |  |
| 529+416i | 1 | 154245 | [1,1] | 1 | 11.728 | 13.097 | 48.72 | 18.60 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 530+83i | 119 | 717197761455 | [1,1] | 1 | 16.283 | 12.653 | 47.07 | 18.00 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 532+337i | 1 | 15190285110 | [1,1] | 1 | 7.425 | 12.976 | 48.27 | 18.49 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 532+493i | 1 | 209689662 | [1,1] | 1 | 21.731 | 13.204 | 49.12 | 18.70 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 533+140i | 1 | 9868084590 | [1,1] | 1 | 52.751 | 12.702 | 47.25 | 18.13 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 533+250i | 3241 | 212658101565 | [1,1] | 1 | 64.283 | 12.792 | 47.59 | 18.31 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 533+300i | 1 | 12667278 | [1,1] | 1 | 34.245 | 12.906 | 48.01 | 18.43 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 536+169i | 1 | 17335245 | [1,1] | 1 | 25.089 | 12.724 | 47.33 | 18.19 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 540+7i | 1 | 61225710 | [1,1] | 1 | 27.229 | 12.595 | 46.85 | 17.82 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 540+19i | 1 | 166006230 | [1,1] | 1 | 19.942 | 12.613 | 46.92 | 17.86 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 541+398i | 217 | 3136979676831 | [1,1] | 1 | 57.151 | 13.102 | 48.74 | 18.63 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 543+62i | 329 | 13319027085 | [1,1] | 1 | 28.570 | 12.679 | 47.17 | 18.01 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 543+418i | 119 | 67524765 | [1,1] | 1 | 13.848 | 13.136 | 48.87 | 18.67 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 547+64i | 17 | 5488511574 | [1,1] | 1 | 31.240 | 12.695 | 47.23 | 18.03 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 555+212i | 1 | 315858270 | [1,1] | 1 | 57.283 | 12.798 | 47.61 | 18.33 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 556+39i | 1 | 3335161830 | [1,1] | 1 | 24.141 | 12.698 | 47.24 | 18.01 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 559+324i | 1 | 231990590 | [1,1] | 1 | 63.753 | 13.020 | 48.43 | 18.58 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 568+473i | 31 | 102956914335 | [1,1] | 1 | 15.397 | 13.273 | 49.38 | 18.84 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 569+120i | 1 | 2640396135 | [1,1] | 1 | 18.218 | 12.818 | 47.68 | 18.26 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 569+140i | 1 | 12114732630 | [1,1] | 1 | 61.806 | 12.829 | 47.72 | 18.30 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 569+296i | 1 | 4971560685 | [1,1] | 1 | 38.764 | 12.988 | 48.31 | 18.56 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 569+416i | 1 | 123862765 | [1,1] | 2 | 26.636 | 13.199 | 49.10 | 18.77 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 572+3i | 1 | 11228646 | [1,1] | 1 | 22.222 | 12.703 | 47.26 | 17.97 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 572+133i | 191 | 2248561024710 | [1,1] | 1 | 37.254 | 12.835 | 47.75 | 18.30 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box | viol |
| 572+267i | 1 | 19540653990 | [1,1] | 1 | 51.416 | 12.931 | 48.10 | 18.51 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 572+427i | 1 | 1965553590 | [1,1] | 1 | 13.144 | 13.222 | 49.19 | 18.80 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 573+572i | 1 | 187640310 | [1,1] | 1 | 67.329 | 13.394 | 49.83 | 18.94 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 575+36i | 1 | 309166 | [1,1] | 1 | 53.456 | 12.760 | 47.47 | 18.09 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 4; exact box |  |
| 579+436i | 1 | 18320492190 | [1,1] | 1 | 42.713 | 13.252 | 49.30 | 18.83 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 580+421i | 1 | 19431722310 | [1,1] | 1 | 9.971 | 13.233 | 49.23 | 18.82 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 584+441i | 1 | 427999 | [1,1] | 2 | 9.127 | 13.270 | 49.37 | 18.86 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 592+533i | 1 | 11635390 | [1,1] | 1 | 61.886 | 13.401 | 49.85 | 18.99 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 4; exact box |  |
| 593+312i | 1 | 5881311735 | [1,1] | 2 | 15.421 | 13.077 | 48.65 | 18.68 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 594+233i | 7 | 44511621 | [1,1] | 1 | 43.140 | 12.933 | 48.11 | 18.52 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 595+416i | 1 | 1399795215 | [1,1] | 1 | 57.943 | 13.261 | 49.33 | 18.87 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 596+245i | 1 | 58110 | [1,1] | 1 | 8.333 | 12.939 | 48.13 | 18.54 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 600+401i | 1 | 239636397 | [1,1] | 1 | 51.549 | 13.250 | 49.29 | 18.87 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 604+385i | 799 | 20121245420430 | [1,1] | 1 | 42.965 | 13.234 | 49.23 | 18.86 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 607+100i | 1 | 2574894 | [1,1] | 1 | 7.585 | 12.928 | 48.09 | 18.39 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 607+486i | 7 | 13932471 | [1,1] | 1 | 56.208 | 13.383 | 49.78 | 19.00 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 608+377i | 1 | 1629833205 | [1,1] | 1 | 54.225 | 13.230 | 49.21 | 18.86 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 608+497i | 1 | 1158231165 | [1,1] | 1 | 9.348 | 13.398 | 49.84 | 19.02 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 610+473i | 119 | 7055856885 | [1,1] | 1 | 34.629 | 13.374 | 49.75 | 19.00 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 611+64i | 1249 | 2504622198 | [1,1] | 1 | 45.501 | 12.909 | 48.02 | 18.33 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 611+84i | 1 | 9399092430 | [1,1] | 1 | 45.150 | 12.928 | 48.09 | 18.38 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 611+434i | 569 | 13954130084895 | [1,1] | 1 | 52.481 | 13.324 | 49.56 | 18.95 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box | viol |
| 612+325i | 1 | 118862198 | [1,1] | 1 | 52.989 | 13.146 | 48.90 | 18.78 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 618+463i | 119 | 2852619351015 | [1,1] | 1 | 32.010 | 13.379 | 49.77 | 19.02 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 620+351i | 1 | 3157895910 | [1,1] | 1 | 51.203 | 13.212 | 49.15 | 18.86 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 621+140i | 1 | 1767978030 | [1,1] | 1 | 10.663 | 12.997 | 48.35 | 18.52 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 624+319i | 1 | 7156436430 | [1,1] | 2 | 14.711 | 13.161 | 48.96 | 18.81 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 627+68i | 1 | 8282149590 | [1,1] | 1 | 8.134 | 12.963 | 48.22 | 18.41 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 629+460i | 1 | 144670 | [1,1] | 1 | 18.065 | 13.399 | 49.85 | 19.05 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 632+317i | 1 | 831803245 | [1,1] | 1 | 32.540 | 13.175 | 49.01 | 18.83 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 636+259i | 1 | 27790174230 | [1,1] | 1 | 14.288 | 13.069 | 48.62 | 18.73 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 636+311i | 1 | 1217533278 | [1,1] | 1 | 35.712 | 13.172 | 49.00 | 18.84 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 637+60i | 1 | 156845910 | [1,1] | 2 | 20.668 | 12.986 | 48.31 | 18.43 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 637+300i | 1 | 24629982 | [1,1] | 1 | 10.444 | 13.151 | 48.92 | 18.82 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 637+432i | 1 | 17093310 | [1,1] | 1 | 37.469 | 13.378 | 49.77 | 19.04 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 639+86i | 151 | 7393105111 | [1,1] | 1 | 49.871 | 13.016 | 48.42 | 18.50 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 641+204i | 1 | 142859670 | [1,1] | 1 | 41.089 | 13.082 | 48.66 | 18.69 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 648+193i | 1 | 87815 | [1,1] | 1 | 7.489 | 13.100 | 48.73 | 18.71 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 652+583i | 1 | 16195792470 | [1,1] | 1 | 42.193 | 13.591 | 50.56 | 19.26 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 655+182i | 391 | 1025188058895 | [1,1] | 1 | 26.080 | 13.118 | 48.80 | 18.72 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 655+528i | 1 | 38431470 | [1,1] | 1 | 60.906 | 13.539 | 50.37 | 19.22 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 656+429i | 1 | 8664165510 | [1,1] | 1 | 25.038 | 13.415 | 49.90 | 19.11 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 660+433i | 161 | 5707865507190 | [1,1] | 1 | 31.340 | 13.429 | 49.96 | 19.12 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 661+276i | 31 | 1020099559710 | [1,1] | 1 | 13.877 | 13.151 | 48.92 | 18.84 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 661+364i | 1 | 162768606 | [1,1] | 1 | 10.923 | 13.323 | 49.56 | 19.02 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 663+256i | 497 | 246495975726 | [1,1] | 1 | 52.555 | 13.153 | 48.93 | 18.83 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 664+299i | 1 | 969227935 | [1,1] | 1 | 40.422 | 13.207 | 49.13 | 18.90 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 664+425i | 161 | 54293869 | [1,1] | 1 | 29.307 | 13.426 | 49.94 | 19.13 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 667+100i | 1 | 7162246 | [1,1] | 1 | 6.908 | 13.110 | 48.77 | 18.64 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 667+420i | 1 | 37607254230 | [1,1] | 1 | 27.074 | 13.425 | 49.94 | 19.13 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 667+628i | 1 | 10577666190 | [1,1] | 1 | 9.926 | 13.665 | 50.84 | 19.35 | 80/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 671+536i | 161 | 131045384085 | [1,1] | 1 | 63.924 | 13.582 | 50.52 | 19.28 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 672+601i | 47 | 53614020621 | [1,1] | 1 | 28.597 | 13.651 | 50.78 | 19.35 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 673+140i | 1 | 20414129190 | [1,1] | 1 | 18.205 | 13.152 | 48.93 | 18.73 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 673+506i | 7 | 26074824391 | [1,1] | 1 | 13.551 | 13.551 | 50.41 | 19.26 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 676+9i | 1 | 913790 | [1,1] | 1 | 18.675 | 13.044 | 48.52 | 18.46 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 676+61i | 1 | 55297110 | [1,1] | 1 | 15.587 | 13.102 | 48.74 | 18.59 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 679+676i | 1 | 5520270 | [1,1] | 1 | 15.722 | 13.732 | 51.08 | 19.42 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 680+143i | 1 | 5371914405 | [1,1] | 1 | 40.508 | 13.174 | 49.01 | 18.77 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 680+399i | 1 | 10282994085 | [1,1] | 1 | 26.646 | 13.419 | 49.92 | 19.14 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 681+304i | 1 | 9609665910 | [1,1] | 1 | 43.634 | 13.252 | 49.30 | 18.97 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 681+668i | 17 | 67810633566 | [1,1] | 1 | 13.499 | 13.730 | 51.07 | 19.42 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 684+395i | 1 | 16195790 | [1,1] | 1 | 13.527 | 13.421 | 49.93 | 19.15 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 688+143i | 1 | 5569702710 | [1,1] | 1 | 36.311 | 13.196 | 49.09 | 18.80 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 688+207i | 1 | 851519110 | [1,1] | 1 | 35.351 | 13.221 | 49.18 | 18.88 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 689+108i | 17 | 32542719846 | [1,1] | 1 | 44.402 | 13.178 | 49.02 | 18.74 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 689+300i | 1 | 1590436614 | [1,1] | 1 | 29.896 | 13.260 | 49.33 | 18.99 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 689+376i | 1 | 10794711135 | [1,1] | 1 | 20.922 | 13.400 | 49.85 | 19.13 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 689+444i | 1 | 866507070 | [1,1] | 1 | 12.367 | 13.504 | 50.23 | 19.24 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 695+52i | 1 | 964377830 | [1,1] | 1 | 71.963 | 13.147 | 48.91 | 18.65 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 696+571i | 799 | 251448332205 | [1,1] | 1 | 39.143 | 13.671 | 50.86 | 19.40 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 697+268i | 1 | 38665371030 | [1,1] | 1 | 73.123 | 13.253 | 49.30 | 18.97 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 699+400i | 1 | 459384198 | [1,1] | 1 | 59.872 | 13.459 | 50.07 | 19.20 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 700+379i | 1 | 1837780854 | [1,1] | 1 | 54.596 | 13.427 | 49.95 | 19.17 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 709+364i | 1 | 47767932030 | [1,1] | 1 | 20.601 | 13.419 | 49.92 | 19.17 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 710+643i | 119 | 2462401611285 | [1,1] | 1 | 37.779 | 13.768 | 51.22 | 19.51 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 712+17i | 161 | 169297135 | [1,1] | 2 | 16.176 | 13.157 | 48.94 | 18.62 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 715+16i | 1 | 730685670 | [1,1] | 2 | 9.095 | 13.164 | 48.97 | 18.63 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 715+504i | 1 | 1287331045 | [1,1] | 1 | 7.215 | 13.633 | 50.72 | 19.39 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 715+532i | 1 | 43401548190 | [1,1] | 1 | 12.132 | 13.666 | 50.84 | 19.42 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 717+28i | 1 | 5152555590 | [1,1] | 1 | 15.472 | 13.183 | 49.04 | 18.67 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 720+689i | 1 | 300948310 | [1,1] | 1 | 66.341 | 13.827 | 51.44 | 19.57 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 721+192i | 193 | 762280134 | [1,1] | 1 | 40.663 | 13.308 | 49.50 | 18.99 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 721+540i | 1 | 4936852830 | [1,1] | 1 | 51.263 | 13.687 | 50.92 | 19.45 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 724+589i | 1 | 4199328510 | [1,1] | 1 | 7.973 | 13.745 | 51.13 | 19.51 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 728+67i | 1 | 3203943015 | [1,1] | 1 | 17.011 | 13.252 | 49.30 | 18.80 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 728+243i | 1 | 128565255 | [1,1] | 1 | 43.630 | 13.338 | 49.62 | 19.07 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 728+337i | 1 | 12770198805 | [1,1] | 1 | 23.753 | 13.408 | 49.88 | 19.18 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 728+667i | 1 | 573890135 | [1,1] | 2 | 8.220 | 13.825 | 51.43 | 19.58 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 729+14i | 199 | 740024285 | [1,1] | 1 | 31.825 | 13.200 | 49.11 | 18.68 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 729+560i | 1 | 90230 | [1,1] | 2 | 14.047 | 13.724 | 51.05 | 19.50 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 731+484i | 1 | 5416710 | [1,1] | 1 | 18.801 | 13.639 | 50.74 | 19.42 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 731+504i | 1 | 1434525365 | [1,1] | 1 | 11.876 | 13.664 | 50.83 | 19.44 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 735+656i | 1 | 135163470 | [1,1] | 1 | 29.119 | 13.829 | 51.44 | 19.60 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 737+472i | 10591 | 147546408414405 | [1,1] | 1 | 51.363 | 13.635 | 50.72 | 19.42 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 741+44i | 1 | 8919557790 | [1,1] | 1 | 12.655 | 13.265 | 49.34 | 18.80 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 741+124i | 1 | 24519475110 | [1,1] | 1 | 48.343 | 13.328 | 49.58 | 18.96 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 741+716i | 1 | 386510046 | [1,1] | 1 | 7.985 | 13.890 | 51.67 | 19.66 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 743+572i | 79 | 419431739870 | [1,1] | 1 | 30.921 | 13.764 | 51.20 | 19.55 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 747+208i | 1 | 22669790 | [1,1] | 1 | 46.725 | 13.381 | 49.78 | 19.10 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 747+292i | 1 | 5728723910 | [1,1] | 1 | 15.297 | 13.392 | 49.82 | 19.17 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 749+304i | 1 | 164652670 | [1,1] | 1 | 21.779 | 13.396 | 49.83 | 19.19 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 749+460i | 1 | 208274430 | [1,1] | 1 | 27.057 | 13.641 | 50.74 | 19.44 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 750+547i | 1241 | 2680935594855 | [1,1] | 2 | 21.618 | 13.750 | 51.15 | 19.55 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 751+276i | 1 | 2022288294 | [1,1] | 1 | 38.486 | 13.402 | 49.86 | 19.17 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 752+375i | 1 | 12226110 | [1,1] | 1 | 21.225 | 13.519 | 50.29 | 19.32 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 752+635i | 1 | 1076270390 | [1,1] | 1 | 27.233 | 13.843 | 51.50 | 19.64 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 752+715i | 1 | 405343510 | [1,1] | 1 | 37.573 | 13.911 | 51.75 | 19.69 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 756+145i | 1 | 3352611990 | [1,1] | 1 | 6.595 | 13.379 | 49.77 | 19.04 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 757+88i | 1 | 27853815 | [1,1] | 1 | 12.290 | 13.345 | 49.64 | 18.95 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 758+307i | 119 | 6650444852205 | [1,1] | 1 | 23.803 | 13.420 | 49.92 | 19.22 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 759+610i | 2359 | 81368409045 | [1,1] | 1 | 56.428 | 13.832 | 51.46 | 19.64 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 760+29i | 161 | 255824338245 | [1,1] | 1 | 10.601 | 13.299 | 49.47 | 18.84 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 760+71i | 1 | 3861910455 | [1,1] | 1 | 23.657 | 13.339 | 49.62 | 18.93 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 760+559i | 1 | 14079144495 | [1,1] | 1 | 28.744 | 13.781 | 51.27 | 19.59 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 761+176i | 1 | 1019671510 | [1,1] | 1 | 43.638 | 13.406 | 49.87 | 19.11 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 765+28i | 1 | 695484790 | [1,1] | 1 | 36.205 | 13.311 | 49.52 | 18.85 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 765+752i | 1 | 157570790 | [1,1] | 1 | 30.816 | 13.964 | 51.94 | 19.75 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 767+128i | 1 | 48739015 | [1,1] | 1 | 42.468 | 13.397 | 49.84 | 19.06 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 767+500i | 1 | 2594676630 | [1,1] | 1 | 54.975 | 13.725 | 51.06 | 19.55 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 768+13i | 4991 | 229551512190 | [1,1] | 1 | 33.600 | 13.303 | 49.49 | 18.83 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 768+247i | 1 | 783703830 | [1,1] | 1 | 6.588 | 13.444 | 50.01 | 19.21 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 768+457i | 799 | 681356838 | [1,1] | 1 | 63.389 | 13.671 | 50.86 | 19.49 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 773+748i | 1 | 289102 | [1,1] | 1 | 27.009 | 13.976 | 51.99 | 19.78 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 776+555i | 1 | 130872885 | [1,1] | 1 | 9.303 | 13.806 | 51.36 | 19.63 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 779+376i | 1 | 17042070045 | [1,1] | 1 | 22.906 | 13.569 | 50.48 | 19.40 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 779+746i | 119 | 69604453149 | [1,1] | 1 | 34.438 | 13.985 | 52.03 | 19.79 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 780+623i | 1 | 53519244870 | [1,1] | 1 | 36.704 | 13.883 | 51.64 | 19.71 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 781+300i | 1 | 2436537246 | [1,1] | 1 | 20.180 | 13.481 | 50.15 | 19.29 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 783+88i | 1 | 579315165 | [1,1] | 2 | 14.829 | 13.410 | 49.88 | 19.04 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 784+741i | 1 | 3887286 | [1,1] | 1 | 6.719 | 13.991 | 52.05 | 19.81 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 787+760i | 1 | 346984365 | [1,1] | 1 | 9.801 | 14.010 | 52.12 | 19.83 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 788+385i | 1 | 71706745110 | [1,1] | 1 | 6.687 | 13.600 | 50.59 | 19.44 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 791+334i | 1241 | 374585481445 | [1,1] | 1 | 30.729 | 13.517 | 50.28 | 19.36 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 800+33i | 1 | 430287 | [1,1] | 1 | 39.769 | 13.404 | 49.86 | 18.99 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 800+91i | 1 | 709709 | [1,1] | 1 | 34.792 | 13.454 | 50.05 | 19.10 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 800+553i | 1 | 184807623 | [1,1] | 1 | 42.597 | 13.846 | 51.51 | 19.70 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 805+12i | 1 | 3129265230 | [1,1] | 1 | 21.639 | 13.395 | 49.83 | 18.95 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 805+624i | 1 | 16240570710 | [1,1] | 1 | 36.698 | 13.928 | 51.81 | 19.78 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 808+69i | 97 | 438113091279 | [1,1] | 1 | 32.047 | 13.456 | 50.06 | 19.09 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 808+247i | 1 | 14765006685 | [1,1] | 1 | 17.786 | 13.543 | 50.38 | 19.34 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 808+545i | 31 | 607201890405 | [1,1] | 2 | 19.389 | 13.851 | 51.52 | 19.71 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 811+94i | 119 | 2943292395855 | [1,1] | 1 | 41.357 | 13.482 | 50.15 | 19.15 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 813+812i | 1 | 21455070 | [1,1] | 1 | 42.360 | 14.094 | 52.43 | 19.93 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 815+256i | 1 | 108429230 | [1,1] | 1 | 7.712 | 13.562 | 50.45 | 19.37 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 815+454i | 281911 | 7353847182255 | [1,1] | 1 | 64.679 | 13.749 | 51.15 | 19.62 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 815+516i | 1 | 691578030 | [1,1] | 1 | 25.174 | 13.829 | 51.44 | 19.70 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 815+784i | 1 | 80797470 | [1,1] | 1 | 16.843 | 14.078 | 52.37 | 19.92 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 817+74i | 7 | 1729431319 | [1,1] | 1 | 67.151 | 13.481 | 50.15 | 19.13 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 817+398i | 119 | 121598264445 | [1,1] | 1 | 14.704 | 13.670 | 50.85 | 19.54 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 820+689i | 1 | 55842340710 | [1,1] | 1 | 52.672 | 14.013 | 52.13 | 19.88 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 821+304i | 161 | 12984139630 | [1,1] | 1 | 27.951 | 13.581 | 50.52 | 19.43 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 823+420i | 1 | 86575559070 | [1,1] | 1 | 15.577 | 13.714 | 51.02 | 19.59 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 824+135i | 1 | 1020860295 | [1,1] | 2 | 13.641 | 13.539 | 50.36 | 19.26 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 825+304i | 161 | 118755867846 | [1,1] | 1 | 37.757 | 13.590 | 50.56 | 19.44 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 832+141i | 17 | 41901760446 | [1,1] | 1 | 36.329 | 13.561 | 50.45 | 19.29 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 832+205i | 1 | 3465560670 | [1,1] | 1 | 12.558 | 13.589 | 50.55 | 19.37 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 832+657i | 1 | 19782854 | [1,1] | 1 | 16.591 | 14.005 | 52.10 | 19.89 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 832+713i | 1 | 3408303990 | [1,1] | 1 | 26.003 | 14.054 | 52.28 | 19.93 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 833+480i | 1 | 118189695 | [1,1] | 2 | 9.626 | 13.814 | 51.39 | 19.70 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 840+793i | 1 | 6390672015 | [1,1] | 1 | 33.570 | 14.128 | 52.56 | 20.00 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 844+295i | 161 | 1392559954310 | [1,1] | 1 | 32.510 | 13.635 | 50.72 | 19.49 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 844+745i | 31 | 170351907110 | [1,1] | 1 | 36.559 | 14.099 | 52.45 | 19.98 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 845+124i | 489089 | 105927477635910 | [1,1] | 1 | 13.581 | 13.581 | 50.52 | 19.30 | 32/16 | 4 (deg 4) | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box |  |
| 847+208i | 1 | 13632710 | [1,1] | 1 | 26.094 | 13.624 | 50.68 | 19.42 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 847+520i | 1 | 203389095 | [1,1] | 2 | 29.681 | 13.887 | 51.66 | 19.79 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 848+637i | 1 | 47975070 | [1,1] | 1 | 7.527 | 14.013 | 52.13 | 19.91 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 851+84i | 1 | 25632196590 | [1,1] | 1 | 20.846 | 13.568 | 50.47 | 19.26 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 855+848i | 1 | 120044470 | [1,1] | 1 | 50.939 | 14.191 | 52.79 | 20.07 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 857+12i | 1 | 22341990 | [1,1] | 1 | 7.339 | 13.519 | 50.29 | 19.13 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 859+324i | 1 | 6433910 | [1,1] | 1 | 39.217 | 13.671 | 50.86 | 19.56 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 863+408i | 1 | 25452937965 | [1,1] | 1 | 53.059 | 13.761 | 51.19 | 19.68 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 863+426i | 553 | 57259807649751 | [1,1] | 1 | 56.696 | 13.788 | 51.29 | 19.70 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 864+83i | 2737 | 504051785391 | [1,1] | 1 | 31.753 | 13.597 | 50.58 | 19.30 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 867+208i | 1 | 2210286 | [1,1] | 1 | 6.729 | 13.669 | 50.85 | 19.48 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 868+247i | 79 | 651534972270 | [1,1] | 1 | 49.679 | 13.683 | 50.90 | 19.53 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 872+77i | 1 | 6332140815 | [1,1] | 1 | 36.864 | 13.610 | 50.63 | 19.31 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 872+493i | 1 | 27800030895 | [1,1] | 1 | 38.135 | 13.893 | 51.68 | 19.82 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 873+256i | 47 | 6351534974 | [1,1] | 1 | 66.977 | 13.696 | 50.95 | 19.55 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 875+416i | 1 | 29957655 | [1,1] | 1 | 59.436 | 13.792 | 51.31 | 19.72 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 876+31i | 1 | 61576230 | [1,1] | 1 | 38.396 | 13.581 | 50.52 | 19.23 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 876+619i | 1 | 104169139230 | [1,1] | 1 | 53.154 | 14.041 | 52.23 | 19.97 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 880+191i | 1 | 1722630910 | [1,1] | 1 | 28.506 | 13.692 | 50.93 | 19.50 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 880+367i | 161 | 461982936030 | [1,1] | 1 | 11.986 | 13.722 | 51.05 | 19.65 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 880+783i | 161 | 248543149470 | [1,1] | 1 | 49.844 | 14.188 | 52.78 | 20.11 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 884+321i | 1 | 96254877030 | [1,1] | 1 | 42.967 | 13.728 | 51.07 | 19.63 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 884+361i | 1 | 287801670 | [1,1] | 1 | 32.724 | 13.728 | 51.07 | 19.66 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 884+565i | 1 | 12825883070 | [1,1] | 1 | 49.664 | 13.997 | 52.07 | 19.94 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 884+649i | 1 | 103342028790 | [1,1] | 1 | 52.537 | 14.082 | 52.39 | 20.02 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 884+841i | 1 | 1311414 | [1,1] | 1 | 3.991 | 14.235 | 52.95 | 20.15 | 176/80 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 886+165i | 41 | 2270960121045 | [1,1] | 1 | 17.779 | 13.694 | 50.94 | 19.49 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 886+755i | 119 | 8556132786285 | [1,1] | 1 | 48.775 | 14.176 | 52.73 | 20.10 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 888+289i | 47 | 3678104991 | [1,1] | 1 | 51.031 | 13.735 | 51.09 | 19.62 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 888+533i | 1 | 609083085 | [1,1] | 1 | 17.326 | 13.967 | 51.96 | 19.91 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 890+361i | 1241 | 76762055 | [1,1] | 1 | 5.880 | 13.741 | 51.12 | 19.67 | 96/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 893+184i | 463 | 7261431158301 | [1,1] | 1 | 53.718 | 13.717 | 51.03 | 19.53 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 893+352i | 161 | 1065213438135 | [1,1] | 1 | 23.257 | 13.749 | 51.14 | 19.68 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 895+502i | 119 | 14676843882855 | [1,1] | 1 | 50.331 | 13.941 | 51.86 | 19.89 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 896+885i | 1 | 121366245 | [1,1] | 1 | 19.220 | 14.282 | 53.13 | 20.20 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 899+884i | 1 | 10627339710 | [1,1] | 1 | 35.876 | 14.287 | 53.15 | 20.21 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 905+616i | 1 | 69685 | [1,1] | 1 | 20.404 | 14.083 | 52.39 | 20.04 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 908+435i | 161 | 20197989367710 | [1,1] | 1 | 12.740 | 13.871 | 51.60 | 19.83 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 916+305i | 1 | 104213070390 | [1,1] | 2 | 7.892 | 13.797 | 51.33 | 19.71 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 916+889i | 401 | 2449079430 | [1,1] | 1 | 18.591 | 14.317 | 53.26 | 20.26 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 920+913i | 1 | 1347190845 | [1,1] | 1 | 9.528 | 14.338 | 53.34 | 20.28 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 923+100i | 1 | 1554200934 | [1,1] | 1 | 56.450 | 13.736 | 51.10 | 19.50 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 925+24i | 1 | 94910439 | [1,1] | 2 | 8.620 | 13.682 | 50.90 | 19.37 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 925+364i | 1 | 4869550686 | [1,1] | 1 | 64.684 | 13.819 | 51.41 | 19.78 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 926+431i | 119 | 1772342940445 | [1,1] | 1 | 60.588 | 13.892 | 51.68 | 19.87 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 928+325i | 1 | 31649527 | [1,1] | 1 | 8.771 | 13.825 | 51.43 | 19.76 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 931+104i | 1 | 23490935 | [1,1] | 1 | 25.094 | 13.756 | 51.17 | 19.53 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 933+572i | 1 | 401591190 | [1,1] | 1 | 42.950 | 14.079 | 52.37 | 20.06 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 936+61i | 1 | 27671735 | [1,1] | 2 | 16.915 | 13.736 | 51.10 | 19.47 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 936+901i | 1 | 753087335 | [1,1] | 1 | 30.204 | 14.355 | 53.40 | 20.32 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 937+312i | 1 | 45642207 | [1,1] | 1 | 52.276 | 13.843 | 51.49 | 19.78 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 940+251i | 1 | 96806064030 | [1,1] | 1 | 15.072 | 13.838 | 51.48 | 19.74 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 940+607i | 1 | 16329714310 | [1,1] | 1 | 51.571 | 14.126 | 52.55 | 20.12 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 943+852i | 1 | 65618626710 | [1,1] | 1 | 34.783 | 14.335 | 53.32 | 20.31 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 944+861i | 799 | 33688372830 | [1,1] | 1 | 39.183 | 14.342 | 53.35 | 20.32 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 946+233i | 7 | 72056958589 | [1,1] | 1 | 13.440 | 13.846 | 51.51 | 19.74 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 947+440i | 1 | 216725685 | [1,1] | 1 | 27.484 | 13.936 | 51.84 | 19.93 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 948+365i | 1 | 132435521790 | [1,1] | 1 | 11.411 | 13.868 | 51.59 | 19.84 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 948+625i | 1 | 1990326 | [1,1] | 1 | 9.876 | 14.156 | 52.66 | 20.15 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 949+304i | 1 | 29144767470 | [1,1] | 1 | 43.073 | 13.867 | 51.58 | 19.81 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 949+704i | 1 | 172556670 | [1,1] | 1 | 20.288 | 14.231 | 52.94 | 20.22 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 949+920i | 1 | 5915226135 | [1,1] | 1 | 52.416 | 14.387 | 53.52 | 20.36 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 952+55i | 1 | 5911961055 | [1,1] | 1 | 10.732 | 13.765 | 51.20 | 19.51 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 953+634i | 7 | 2023774599 | [1,1] | 2 | 10.130 | 14.172 | 52.72 | 20.17 | 80/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 956+111i | 1 | 283064430 | [1,1] | 1 | 60.458 | 13.811 | 51.38 | 19.61 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 959+520i | 1 | 40472931135 | [1,1] | 2 | 12.635 | 14.058 | 52.29 | 20.06 | 48/16 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 961+440i | 161 | 6463450455 | [1,1] | 2 | 20.061 | 13.956 | 51.92 | 19.96 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 961+560i | 1 | 28070 | [1,1] | 1 | 8.168 | 14.107 | 52.48 | 20.11 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 961+814i | 151 | 13090341 | [1,1] | 2 | 22.033 | 14.335 | 53.33 | 20.33 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 964+429i | 1 | 154102338390 | [1,1] | 1 | 28.406 | 13.945 | 51.87 | 19.95 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 972+361i | 1343 | 6562942854 | [1,1] | 1 | 7.399 | 13.918 | 51.78 | 19.91 | 80/32 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 1; exact box |  |
| 972+455i | 1 | 2014082070 | [1,1] | 1 | 62.962 | 13.993 | 52.05 | 20.01 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 976+469i | 1 | 858270 | [1,1] | 1 | 38.084 | 14.017 | 52.14 | 20.04 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 976+585i | 1 | 4840083430 | [1,1] | 1 | 37.541 | 14.155 | 52.66 | 20.18 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 976+689i | 1 | 4463059510 | [1,1] | 1 | 9.556 | 14.257 | 53.03 | 20.27 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 979+236i | 799 | 1028706659310 | [1,1] | 1 | 49.088 | 13.913 | 51.76 | 19.83 | 16/0 | 0 | closed mod C0* | push3_search gen (non-both-odd class); kmax 2; exact box |  |
| 979+464i | 1 | 42197259390 | [1,1] | 1 | 21.896 | 14.015 | 52.14 | 20.04 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 980+473i | 1 | 20618070 | [1,1] | 1 | 9.812 | 14.028 | 52.19 | 20.05 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 980+967i | 79 | 19335832230 | [1,1] | 1 | 34.067 | 14.461 | 53.79 | 20.46 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 984+841i | 1 | 1283997 | [1,1] | 1 | 61.489 | 14.388 | 53.52 | 20.40 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 4; exact box |  |
| 985+432i | 1 | 4631081910 | [1,1] | 1 | 7.703 | 13.979 | 52.00 | 20.00 | 80/32 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 988+723i | 1 | 161942608230 | [1,1] | 1 | 56.475 | 14.303 | 53.21 | 20.33 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 991+516i | 721 | 5278317113454 | [1,1] | 1 | 36.106 | 14.098 | 52.44 | 20.13 | 16/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 997+722i | 119 | 249268943 | [1,1] | 1 | 13.563 | 14.315 | 53.25 | 20.35 | 32/16 | 0 | closed mod C0* | push3_search gen; kmax 1; exact box |  |
| 999+596i | 1 | 21262042230 | [1,1] | 1 | 62.850 | 14.199 | 52.82 | 20.24 | 0/0 | 0 | closed mod C0* | push3_search gen; kmax 3; exact box |  |
| 1000+183i | 1 | 5232885 | [1,1] | 1 | 23.997 | 13.935 | 51.84 | 19.83 | 32/0 | 0 | closed mod C0* | push3_search gen; kmax 2; exact box |  |
| 1047+644i | 17 | 3905711212494 | [1,1] | 1 | 67.314 | 14.312 | 53.24 | 20.39 | 0/0 | 0 | closed mod C0* | gen_hunt effort 5; kmax 3; exact box | viol |

## Generator hunt: rank-one both-odd classes WITHOUT a generator in push3_search (gen_hunt.py)

viol = the 16 such classes of the 30 violation survivors; sample = random sample (seed 20261208) of the 1,099.

| tau | d | n0 | set | ellrank effort (alarm) | result |
|---|---|---|---|---|---|
| 182+75i | 199 | 1493938173 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 469+158i | 73 | 527412870831 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 584+389i | 79 | 425644478805 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 622+191i | 7 | 145700020221 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 638+439i | 7 | 210098050701 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 839+182i | 23 | 130881960391 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 983+68i | 161 | 5174663588430 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1047+644i | 17 | 3905711212494 | viol | 5 (75 s) | rank [1, 1], points 1, hhat 67.31, box EMPTY |
| 1146+727i | 7 | 2288436537639 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1207+908i | 511 | 19675377500870 | viol | 5 (75 s) | timeout |
| 1211+1198i | 23 | 522491168199 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1231+662i | 7 | 3072182189559 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1264+1031i | 161 | 1558252131870 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1365+334i | 569 | 227202671223255 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1431+598i | 727 | 1192157655351 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 1454+941i | 119 | 11113513185495 | viol | 5 (75 s) | rank [1, 1], points 0 |
| 835+452i | 1 | 10335457990 | sample | 5 (30 s) | timeout |
| 964+533i | 497 | 82381502122374 | sample | 5 (30 s) | rank [1, 1], points 0 |
| 921+920i | 799 | 155796622485 | sample | 5 (30 s) | rank [1, 1], points 0 |
| 465+416i | 1 | 5325645 | sample | 5 (30 s) | rank [1, 1], points 0 |
| 804+625i | 161 | 16555305102 | sample | 5 (30 s) | rank [1, 1], points 0 |

2-cover search (cover_hunt.py: ell2cover + hyperellratpoints to naive height 1e5): 165 generator-less classes (15 violation classes + 150 random), non-torsion points found on 0. Calibration in cover_calib.py (finds 10 of 12 known generators with hhat <= 55; misses one of hhat 18.2): evidence, not a certificate.
