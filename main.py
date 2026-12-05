#!/usr/bin/env python3
"""news-image-20261204 v1 — draws Friday 4 December 2026 in one image.

Pure Python 3.13 stdlib. No network. Deterministic: two runs write
identical bytes. Renders Liberation Serif/Sans from outlines embedded
below (extracted fresh from system TTFs at build time).
"""
import base64, json, os, struct, sys, zlib

FONT_B85 = "c-ri}X}4|5avbzm;L*dmcvfE}1_RvpeQ%+`kSxgv3^o!r7!UqCt0E#J*FNvA_oR0%J{WyDJIC2;&oyVws%#@8|LxEI;CFui_kQ<({H>q;+Q0qTpT7V6=5PP&pZ(gZ_1n+><-hpn|K<;V_G`cX>%U%~^X-Q=f8!gZ=k>EZ@q_<AULWY^e&Ez^Kg@Z5*;@;7&Y|D0GV~``!pCa!PyVK#xLR-P+Yhzu`&D~bti0Mw{Pk8|e>G;sz1>f&EB3M}{>E?oKi_`#XZ&1quJ`Ba6<^fw?XSNWPq$bG#Q72{|MzwE(I~#2addo9eXYP4xc{=QxFO=E@Y%a`W8ni&zv6wucAs@V<=*ueU&OW=KCmn{i1%Wxr^wIVn{2aRab0n}?yT(x;(ccuSJ?B4_~LUH`4ouziX-l<KMz*4uh;(<d<0_UqAa`#e0tq=t_$Mpa<$=^*J~wehd5u~R|h^YUpG`I-s-qlz$5i>|99gn`n}lRc+h*t<#;7h9QPLLyi0lizU~^*xodjgM0;jP_vKT%?{}2AHl@Bpx;I4W-Y})*|Jy6Ba+dC(KUc!TlzHD8cEIZnCZ4L5mxKjqukYZK-p5<m%Hy>@dtixQI|Zj_X~UPNXv0IA&(v=xmH^Vgt8U%me6EPSu<^ew?r@G8+j#OAb%-<G&E($QcN5~}jptsh-TxisUaaC!-%U8{z16Yr`aKKczBfA{zCO@*hj`B<o_XBsb{xsEU)Sxpo!7>HiJjto+=kCWF;s}qA=qK#?vMU(*WAs`1BT7b9d>W0b$s@o`o`<t!`S#hccB`;;y!$<_}{x`t@0l3#rSRae%pf&T<z6x80XzFJO&h@SY~@YMZpW0SG^T{+q_F%aNT)zL%~ALyOK~Y^PVr9%5nEA_Q=2<#)95`jhEA2>gj&I^s5@7yZ-DaoqUgPd9-;C_Qv=&br7Hq@8QL{8Rg#Hl`0M~bme_!eAh1e_JSQ%@cpm<TUhA3&fEca>9EHJbPQhlef_0lG49JPQ0w<{_iu6GbHDel>L}dl(4q@k9I6xIRdIvL>>jo`ty?8_n3CcRJg}_~jsVv1YFwU%(QpKC&$Gn7$NrqS!+BNm#KFTmob|+;?Rd%91ro0o9dpH2<xOIL4(Qf#kNWF$U|p^*;=#aIJlM5(<I<t`7(UjEuN%R$-3KbvCHK!t@j>Pb-q1BW6csN9J;twSSMdz&w06zw>shf6o-j8Rx(r&lu6vWxr`JmLdxcucea|Jtms*8*wflq?zWT1>z}5R&YUO^q${Y7k+v|VJrg%>SURJ%&R(cOTUSKuqeTq_QSXI20j`c6GAe6Ad@VR-V7KR8{>~~$L)Xu#M71@2fCw2riPrb{-lm7aP1Bc|f$MoQs;vOa5Q^6zOuUW!@zR%d>Jl7KE8LD|)ds?``?kQ_=p7G|!cwHKMr{4{OdwKm%ZpokfbhHQG2KV(9xv$}b!Dx<a>-xi;c28dAS-l6Is`B1er`Lg1+B^2&z@K&4(#l1KS;eb8<&#?it5;{&O4ilFDnpO;_-kkgZaqr2#l`ly+Ge*JQh!1k{y%&huCl@hz*!jdWUhn*bXS9F0#<q0DxdH|;WG969kRtelr+>yX(M)4;f3zk6fWAqTW?_{E0h<kPMv%i*GZy2#M^@1@;ii+igPWqZAFDAm~b}WXU>ir!otfyUnSA_nwPC|gPNY9ho}x<Q^!eL4MjB<)I9d=HF))4OT$%zQk!tqXvD6vtk}0NU*bMKHvM&A3Z3|SCJG*(R<1z2kAHTY1^S*Zvr(bf6(;QX5&llKzf<k+Z2LQ#tA$hY=RY~`e{}C@+->wG@>F0wB|>|i9_MNtY8Nc+@(DV0a`Az5uc+-?wFpP*DSp!wSBhhP3<9Qig~V=`sl(Gsv9=l?kcdCSD)3?{a^K-0=+DL}W^~g-`%;3z8?h0GLo-=i*ub=VSjr)<c)(!W*(<P>vrLPxGb<NZj?Q1m_xw6K@4@FlSm#&(Z<;aBltil&KmMq@f+x~q$5)N}0f|qEUC|K=FlOSez@qGKksD-1KqPS%Z=2C9_S``&#ah#@kB=LK@4uvoU0h}aWp85P{lY*~ELu@4{9jBn^t$=Cg`d}JK)^e%)6f{mBc6j|xM~mYvcU_0S}3xH^Xe-q%~Qh~Uj0f>Dy-q%YuK_cH6UN7(3yStqFZ)>0dx6Ads6wD5o3fefxU6>2mXA$?hySGJSbJlJ&f1_@I$bY1xo_`TCQ;|_`tzBAwz*Ums;=!w9xkVj_CwGp-;belCkYuMBj9htFF=;vLILg!BF8jpti3MGq7a18CqndItDgp!FFL(d5w!a<8snp-WIPj6|Qr)2y-!Q^uwWE7FT!j=DIU-v-b{>W@s=toDpdbd<D)LUTt{XB@EfPo(Ut(d0)xou7a+l^L>}_<!ME#XwuC>aJam)Bw}?Kf<4enB?7B4N4WY-xnRo;SbunBg9rKsI&$CX$xr)ew4kkrLoMYt{~dYf{YSm?8Mpo`c;`F4^Pb*$3Gci>sn9#84yAYgq<7xZJD=&Dmyh20vUk4iouBZ|8SsaG>?`yqcL!_+URMpTaX|I$kSd*^yB{hyB1E0X=c`D!<f^IrXV7MU>61452|1VZRm`;1d^57h_TjPKM1BD2ApRLeTx=mYeG~D4d3P-T3?h@J_xDVizNAOjiJ!{A*6^u#6WE-}qdi}3XNzp^m1KVZve&J>+{btGyJDS~a-5Rr=fw}LY1y%+@Zs<nNLk_8-jY{id=<H-OD_U<^jCaG*YAG6qwb|Ixo{<y6ISnC<hP%^r7PCrENH>0hnH5?6KT@IDCBz6r8&<=uNQg3B9HDS_UMY-v<ZWlB1Z^;4MNlMx)r>Mmzj|;b_le3uSl6c+v3lc#$m#{^5;u=B46_IxnmDwgLT@|`?DZo+B>B3w6J^+)HI}sm<kgWxOUMwEYMPXpON`2C33IjdRREav`vrhQx7>KVlVJQAVDWE*EAKom*cF{S^8V#q;S3Zgog?x2Y<6NK7d|pit?}%t^vn}`KzCf{>sC=@`TUklh$Ef;JB<OY7c8gapOu6&f}dH=ML$dB9wYNVBH6-pLBEo7?n@w?KMBp@wTTJ(bQl26iqQ0`O&NE7(^i79n!N<QXMq3NNiC;>a52t42Q7_ACA?2anMjAXh1UMIR7H?J!tr)tNC-`WJFxC7JuDqab5@Ky)4wEWFP9cf@k9HpP^;zi0yHupY)Pp^`);6gwyAQw}$^cWqcKJf!%yni1@1G`r1)_?WO~q7HD4$3#9vGSdhQ*F(Ea(ch>Sgp~z$PoUbBJSoKD_A~Ui|1t7OmXNX$T>LsO{UrzjpC2d|(Z}#FZEWV4{--5d9yf;~uzxhc?$jRF2WNkZH>v1qaZwci^)FLY~A!kH(y}&`Q*R?IwVDPv2RPeVdtuZoCBMeMC;Z=4QmFQY^J5(doEt7XMGenW5V#@largn{VMtZS@iK(lhqa1P*1w4e;)n<v1L9jBJ(A+yxnVrWJ)fpxtaqb_A*P$&u(KSk?bf2N#@tm_Tp9ix|OWEy7H>bx{A7#XMB8;v``61U{5pv@mn2KD*KJ)Yf-!Dc<^Z1eP4m&K=TvLQP#eK+g!a}mJTMz;)9@G-KdN|swlU0OG)c4ru2$1-Y3di1}t(L)5b)n)`&nMH?utmMNX2DV%f>vdmM?@JoRg5PlL&AlK($BcATCUiV>jr6cQbdAiL=C>;VheFPcFTk(1mz5unt?Gghy`zL-k9+)9DY3n3)!#d<;xp%S=#FxvDaT_y++Zt$BASW>K;=(Rk<&;(Oc-+<^>x9r~bwqOXv1)eM%28MwuC|tmy-Ej4K#VbG4qC5f+J8q(cUa*l>avg1}VqlrhX~&N@>coc=L81J@GUl_EB=M0)2;f1})h>t5Hbl^G|3wQpv*DvwNyn!wGGDC+~O%!+3_gC)_s;pvu)^~aSnL$N*Fl1yli9d+o2+A_7(leujalo=@AFp?<&R`gnyr0a-G<1EW1X%=X|uPw85jKyIJ7oiee46JE$xXBVPQh1d+V~$AXAhzd0!4a-J&3Dh<WyBWz+n-Fw|KHTh3h>5t6I4A|rG}ffZfb*dl!=ImDW0pF50gEQ&=C{)fF~TjW|P9|#%p0pU<>%W*PcMoaQ~3O|Lbm5nBU*1#$IoOCBD~_o~g<QL$!N51)5-<D?yi?BWXR|(hjLqOG|&dURori`xjL@SJKNB<F~DLfBS^g{oCHOqO6Rr*E5tJI=b{3--a`TJ77TaI!Fbpbyt|t>3q4?jPtI}rpNI*tlzZ!_iriPXPc3W3+eT3OrE_KSkk(G`{+y+CjI8UavUyNi0cjz263JCqP)Y>Q(nh|F3+vUmKJsJLL}9F3-%ysTdqq}o~WyEb#H#@94QkSnJObwWMp2?7bz>ceUH-4Oo`#B9YY<Mc7>5?0d=^^>%}tNpSXbkp1Ocnd;gt};6~P$)-TMF{S;e?dadHmotUj*%oY?i>%d5nsSXUYY3$wP{s26NxF$q`DhWFcHWE!TS;DGOdF#E0&h3oP0G&F-Z_a=d!YnlA_>ls^7bCgQsx!89W?*9)%blo25-){4bENK+Ls3jU6w<Xex$5xGndoOV;%@srEUMUw#4$erq(BXL$YA+v*t7y@H-^E5gN6}%lR(6V`hcMbpDJuc?rex1ZkKngJTROkrU!wz<fb_#7OvmjL3|osbnA9MTh{)$-Y5gMDSXJ^%>?LcFT982S0Uj}?^~mUgezVp5_E?Nx~0ryxyNzS@z{cP-DD$y5#_GfVj^-yvXEt%(3;~!B5$}xz}f_mCM5tK*kVAejwcc>&@MdhJF=*ox!10H#v;iQJjm&_@EmDnDAMu42Z-$e4u=jL06m*{%@g1argTq_lrFJK^zfJoCaRc#&s$O`Gqen=3l;x6jee=rGAKW=dV`HjHB<o_!vB^UUS@q<vMI+Hj6%>M7uZGmn-P8;tsUjQ)|_5#y+lTq6-Gem8kU5Iw<_;T{4X4;&FVp%a@fDeMaj+Me%}>+gwWp8${U8YZ~ZNC)+ljf<DhVb=SA`Ithg<z@B()hE_~gtO*VXhV*0SmZq6sObSHp6MEJFnN&Qj{a)st2CUn5x9Z`CxzY9_Nq)v;3VvpE_gBynyWk<Nhnt#J;;H4?8-_lZzz-p@kSkjciDlibl!&7AXjFxJ|XDegg6De(8thUU<R#z682dADYMi?-64ntqkL@LWxEFx!(qdlIjQiR@qnW)|1y<yF$LXgGBniXUX_hZZ`mX9fYDvw(^?^(y}wZ~cNESf+=6hj-h6&ozeVO$D7=!pPQ@O5tQ6=?cKL&2orj68HxwXj?94#UZb9LAa<!mOMAlCkMTb}<rpCewwoZj})xoIt`DN{_NCKwff^p^E6=-s>U=?A*RldhbR&GNgz4(}phsZ{o#I)rDT6r-V+7Z*43P-4aN+seJu}NxZb)w|G}wue!?LeS}J=N`L>okHD%yQ+<C%I(9fkJK_YOrYw<Fq^3IvapHgZ{ncWET7Up%ksK8%9x|Lq?8DsxY_q((;aV(i*msGV;VowlQQpt9655-UeZT|=*Ih31k38+8p8(~+<>8$I7{vSU$43#x4n82f5{Yo<9^3vmQT6c1$XrR4*uVeDQSGkPb^6B9AfqI}6LA1A7&Gu3%ibALkoPnZi;gHEzCEIZ8g)&q1d#+pbtwNoGXL+Y#60V(sQiD+{Quo~1b9GX6b`%)!}enE<-BK&LGpyz=bs^~Ae4U50YlmV-pruNho|ZWk0mhCOQ$kye0W+8Pe)xWN>KfV##Q*3Ncl(DCt!$Zg^8ZMoAr7U$ZsHBrJ`9@(lQ8GUq$`C<sUVps_EY?$B2jji|RB^{Qy{LM7YBQ05V3U)5_eph?_<ifCA3D2THNmcJme3asS}cj$0)m3MC;5{bV8irU3+UDLi(Lg|am7tJE{Uid=^3$~;VaS<C4ufoWaL8(+Yo|Il|{p06N*)tYW-Nnot9kI*?R-);#jLpZ|~O2QSM{Z-^`XZ;P{EqzA;hE8f2213YrL#t(Zb=~*Gi&12WZ}+bvK5*)K14sO$Pp=Fx2&(GtYFhvCYT7Zf12GC4G)k8G9-s8L2=;sx1>BgqBakn60_(0z^+dpQujR~Vp1Be@=uww<I~&_G*g@#Jyt)wEss5=B!j*x1V}Tya_K!d6R<xn9d9TOc4%hKV)baQ7Ppz#N5mHr=_7_*7`&W@`I1`RgW<;7y*YbaNzK{K6xwU;2g>C3>o8_N;?0?*DXG>dtoOcl(r$rA@*nQh_<iljv(-snINwZE2?2gbzAp%lHu)OU2q2EdX)1wF@C6#gWR7f+ls3i@fsnyNr9=>H$u;X+6iB1C+dz?#WE(U0{7M>*G3&S|*8QllOH?L?UqlzZJnc}0S)*WX3H$TFe0GVNz4H{n=B?D43du)=fC>qT#C%odWs#T3j2t0$%&W2W_C;~4*zA_S9^hB?yPMV=Q+?5`=>Q4k~>J8blgZ02!4is*6T*F8Y-7hpqf&7Knh+p>iYG76P{HOp(EL2~@JT<zoH?Xhr1_`6xYRG|Cid7y$l{mS9Rt3VdYP20eLi++b_mE}7=h#m&!=@rzOPuW!?ny^>0cURpJQ%=4M$--s&<~3hLAs$aX1`BB#{tk}W)1P@gjwN<m~7e8>4v8}?~K|lGY@S?lQZ5(UEME-w*Rb1CsmXL`Daj#yG1itBZL%joX$G(I1Wr1vBCf7^d5SPO$N_j(Ovb{L!MmXgRV}OczFdVO<tF=q@vLs_-Lqz&cL+qxHDv|8g&R7Jn@*sriav(5xF-byxP43HW$_%$EP5ZJ{{b!Y)nj#a$O}(9Z_p@L`>6}7Q^GbMAQrL0$N0Bas&ZHmk6uRf&xM5(`h0uAKXk~)scQWZe(XB3V|tC=eTMQ^c?%L5unr6qgV~TE2T$eoxM&-G!-f4rCNTuI&$xL;>{qgMv@S5Lk4yyk`Xj{&1fj}R~uA3O8BvZ#mvV&++lJmdb)OWkWFir*<wRa*{|RFln6zZhV>YV%palCN&WE1y;bKHSXyBHgSKL1CbvdUG4k|0LrnF~8QCA^$m{Y}*1@6pSe!G(n#XAe&X6ao1b$41p|bUnVu|M3+E$cfkWB24^NL*j#}LZvz4aL?L;adtY98SYt5-P8HtgLmsV8Qm`Z;T84N5dTFb?r;Kt$3k87PX>`LGX0Q+BrrGw;2>HH-bQ$>uO!2|+(E&*YV;u8>koanJ}s)M+WvrH+Hc;sHe_#9(08oA`w9B3-~9%4%RLtMz>3=8H8eX!dg;0m9Gn6=bI@K>$26JQl#}F=T7_wi$UpYAL|rsHIS!U||FcCXov3M9qP!i4MWc3<JGcTtT_g9Yr93>iHC%uiYI>U62cO6u5*~6@0a5l|?jF){Kl9jVPf0w6W;PRhbuXBIZ7zZTP*{R=dlWSe09mew05v3VOFrz*1GWtEOARzpUz*|G^M+=u6<Xmr_Pm5XXONRnou1d;*lT-5u3q8QCL??A|tBd>A8MgDOJJAP*fK=8vN%q)MkmKz^hELWeHt|E?_R6Q*cHt(q19Y$#9o%DCGL1!w8_L~R(Y%Z-`z`y?|YX~%FHV4Ub57N<vhAd<+MFay-W3NVcBQH6jRR~X`50zppQ1bB-~J*viZgh&C=!kG1hc=Pnpu^^hdJFiT|v|Q+w2&2sN0K2~)r<mzM<D5-;c{6M|F#4TXE-1HYyuS_%j`A>f3#%~=9dHzxuV&)*-WlCYd<7HQP_F8Ic*3JW!LvWshxD}?+xATPLWR#`&s|pC*GEE!>I9EOBJR0RB}%)<7KPDyGcUu21b4>6#$5dL3t()AvgC1l5fku0<`Z7U#8{(0(xU?oZbGALvU_YW6b$IK!rvgg3Qh?3C$>fvN&~4k`zCa@%R0d?fQyysuORvaUrdk%+#}}Vp}9#l0OLR{1cP~O!WbbIM~%(B=sn`XHX<4%SIjV1%ye|QqxQ&rEV8xPqNj}2Z-4Y<##U!#V=6GZ$m$b&ibWKJCq2kuau)^qlKQ8r#S-?o$H{2I?me>ORR@XL(DQ95>R&2%ZaFQ1&Zd9sqJ)|@ZxC=)gjxz>y3(XiXfQ_mM|WI^>UVUs0!M-UbRt2Hrsf(ds;XX|G(u5WMWTjSF<0in^)lG{ewEcyM`uGo2ap4H*6DFB8J!A7@}_f2>Ku0=BA}8D1}L36hq`R~3{&UefKlgkV`z}DP*_i7O^J3WT>;`U;Gi?I9R^5HJh?v~e|99YhFA%Tt!Ms;;r+_8><Z@!ru$9oT-eAFjIJC3u>9aN!bvBP7a~tD^35l9#Ow4HpHl`?Fwu1P&?PKoG9u>>Z>-4iMKYm%IlWYaJ<9Zwb~wH#_(ABX?r>E3==J%+66Mr9-$)PmgI3GST~gZ@7lON!;8E(VEvud*v@(*%)Ya(!l-fS2%u!;<j7q5ZRQ%YN#oZE8@$e1bVuk0VGVjp}8p`|x0~jnXj|27kl9%*5pS&anB|HGb{xfftov1t((+`_<er@$;e-vzHUGB+>WL6{7%M)A)Tq6>?O+#lGNz+uki9}97eBKPmW065EY{^^^^Aci$pqJ=NfHUaEaud_lf}6*z26iqNoEy`w|FQAp!XhQrL%YzoL6}n`Vx%?Q4v|l6Or!&8lAis=Ox5rgh8g09+m16kKU|yO+9S{|0T!R`=3<GOJSKsqsUu<v2Fh%UcNgSz6J(1X$l}<<dTN@q&X!B*KyJ{+pM@^)RRWQ+FdAtD9~E6-G&DT68+3smxxnaAOBc9?<16MBX9bQs_iK1{xJgpGv|!wU1!2!QoZMkB%@O$JY6E0~S{~Mx2fO;@GZZ9Tl=@&s&L;wUV<WJm$nL`+l`b`sc}$u!nRo0>(KUnSeG`d3f}wk?T-bR)k-0hmEn14qBHpb++BFzGxqJ|rpxLOxoXF%fHkSi1xOZd`X<_M?KCWWYA(sAXkuuYgP?a6Ks9ecdU#O?w&0gi#4tg*8t+@CXfynC>CYBU`Pe{nru~%^lH$|Ki&_GZaaPMGo*z>Vs*O45rz;x35p(4T-S5|*}q<|JR@jZ<a5iCAF^XqZuYdztqy~G;8qV>3eWD&@Q3fpmbG0zHLabl-H6yX5*T1KRZi6=#hcy_0V*_^>V9F6E+LFj-@LvU){hFu{=#6|`6F+MIGQJm&uLzYyZg*NO_o{ZZ8IHZ|SEb7BEuvW-73;zoPPQMJzJiIRZdS-~787PFNZz6YK*<Z!(OnH^WXNe#De-V&jEB>=jRUJCG^O#!%2lF6}u(ZvhUBa|W?)@C@s{lg^i%;qIK2B;L_Y$3G59*0Gg(e%J-KINK2>;mO2LNZQ=7q?`Z~G*$=zJxaf_itAN5<r1rvsh;3-?8yLQC<u>;*=ndD4H_aS-HI!`&i|mu0?Yo*M$KiZi6DfDPlq$iM?+?KY<@)fGU&RAQZrb)o<)p2;)|6xo`D+z9#WI=YEg^gs())=iv;B3m8C9h0Sl?MBVDN0y8_3Fb<GTq}=0F{~|4N>LWETSU_V#d3nT00>lxk9h%*)Rai?yW91l7layt%2F#D0+GZaiiDz4JNE;u;*1?}b^$u&F(*S2Qv(nu0ZI!7p8FN-jk?D`k$zWc0(l1_h3`wHG@LiS){4!3&o<dxP*~y}F@~H?B}||KXze%ihnGi`b<>x|;~ReoBPd2m=KAs~xLaP^bjM%wmG9dLG~LNEgf$cn@b=BLqOR`3O6BbY5~BI_TLGe9zumz|OUlvfCJU_mdXKF7-0Ucc=&p9HO7668wMG_4yf3e1<Nw{aE$MZq@{V82!P?TTwDNiv9!?c>)2CJT?cPD70-&b4_euBmK5Uo3SmWjdXfM?L^xEOXbe3;aRgH`Hx=oQ1f7|rzzb$cBEM^h!{mH79;E2NwpSzyCAvs`^nkuY%lM36a60>bJQn$dni;(a22D#!dff4rW;byR-jY#<kPq4rB;P>cN8Jc#KlvhRh^*<wss)n|9i=)Bf?|A+BQnH%o?xh^mh19v(E+rLlwXYRrE$(GV7{Jv2O;ymY#fId3iVo#{C$*{YsmSG`vzT1F`;URm>jkh|>mtn+_gq{QvuUHL!|b|V+^08@DCzcSF_c-ib1XPUnUt&UFuRRA>?XTuD5{cn@5*6I=>gCy(YlIE4=Y?uf4L<?BFyAt$Xn&UL(z|=ABKWYxUtMefMrPyTgSLwpj}w3ZNL@Lm_n@XJyL%MVq|tWJS*66;iQqI4{3&`oY1wiY!Emm;%06BxO-UcF@kCqftw5G6#$TG!V~$#B@2&i<QWmYcV#(S#QzE&hSTkeBWipx0%bli#m8b5`g=!j17c=naFNWNE)-XV&pr6R3mKUlDA$(F4^^yl|I?>DD9Zutrh`alkD?75!RHibt_G{f5M=~Ql)Nam47=3lm-!TUH^MuwC{!@}*WGZYngwcuR1>(uTbg5<sQcY{S&!2kE0juz$K{L8`mK9`<nzGUQr}-Q>IWD%HbUXf=<}Q>LRItwvOxrCyw>J-8NK3+UJ>f2`R5PW>C}6+r7w$heAfwuz_~xJloMb>N<1egni{KdXdI$6l{lX`G$g%eR}Cu988J!BUKZk26ke_<$dI3f>}U9j<DLo~J9>vLLJ6Hq=ERowoVkk`6Nvfh=VF3LL=w{Y1o)R(9;Z`l6ti&#e$Qv1e$PeXZ=UfcuEeB5{P>Y?mO2<w(S<bf01cJd6QaG$y9bIsgae?*UJ6a7x|Ji|Tkcz2rUgVa2;Gma#u+j5q`p9WN3aRNpA?ZFBJvOUuv4QUWgZtmC(B2`m$H)$-?hyqHMd(&=9;1E_{BBbF(tY)m@)htevw2|+!)1Fx~S_bXhw$u39iv>vz(w|5Q;BmhasMLFbmLTib(N=;a0wZ%v$sda1ZJ!MIx^T)6EbZI3`RSPrX2HBC1RO^QX)R5;FnTeY_Ox&{z?qsjUe3No8(^mttoA0J%jj1;Q~ZV^AqB8*VKHR)x=xTb0<n6iC9T2w1%oxQFf_LQ8>fqq!L+)`D=->8(a8MK+hvfrQA4LM^e)QA3}iqVKWMnYHN#j&Z94w>SB1fYweU(<bxC*yGDMtseobtk~{S0;WRYb_Xhq+a0E#+Z|yZw>uzK-0m<{-0oQF`^E5`F0<Sb{HR3{&nYP7?O%>}Aduv$U$;*M;v2jyeKA9pn|+Dsa>=oKokvCvGeU^hmLN=RJQDhiDHzL0cs-$_jH!?&f{oYTAdLFq{zs?4Wo!J|yQmNPlwaD9+{jUaiQu}d?BNNPf-T|#@D^;&DPX_WYhz2;63ln7;;(jG(9{YSpEA^VO91Ij1F~1;o>Nt@E>S}ZCReWK-B-!z%0w?54(4pS_4HJ#1LygF`GsB*Lp!<;Ovn?X=_DX8IWiAMkzYBThDQ03IpR^m-VfWn5p0h^_XxhnYA}Uov&a(%NQg1Pn+4srpu)lU$4{`J|NOHBbv<wvTTpsA^@$(+{~0i7Xu}cKRo`6mo1eFD{$Ksg`#VjW{q=-f$fG>zQP%V*$FJs5j$h(Y?v~Ewj@%ky;xp-yW-_}nLB%xN6KS?Ca@TIYaX7;@$1w1q<JQ$CX`mc9bT#h<nSM>=IPq;`yXXxbU)~u>3+4%aU_Qm94^46b*BvJtPLsBg$G7?^&~-y^8HBO)me+7xw8(iu@r1Wb=0{UMa&znwTvc1x_&W$EerhLGZzZ&B6MjbOoDp+kgie6#*vVlt!&?UVj*3s!2}!ic(OaIy4X~4_oEaT+8Vx~b*o|-@KJNS`I;jR-JEKC3`k{-=DLQP11kq*k;WJ&#U}CR8_A#~vOSICepfh1sXJ^AMA`@;uiX~`*#eP7sMhmT&5-1jn&Hqb1)nfIBIB{FF1(nB9OmP%bGKwh~#XOE;03~4*gLp-40xP4Kkx@*`DCTh#gBwy5Gk#eV(=v)#8O5B8VroV)BeK~j@;5QgoS>Wn<X6QvZiw+yq8P;z%dy0=je5qLjr!j{+o)er6Yf8Wt^Xvp{)xNtUwkUeaUvZ{FU%zFKtUJ2T2wVSybtZSiI^@b|1?jJX)#a;wI)_0ih+OT5>CuqUEcz-zl4VB3U;5EPB5ZX<>w#|&5(x@sNW|b58IH3tT=(CWUCZdPxLP}p}D`{dfA8BgGq#w1fwEOD}i1|rWr?q;+D<yJ17q6HX-4T(QQPz&-5M5^1<n0AT;cJJC7|kI`yv4%!!Y#ol#^Owzw|}5E&*g33_}C!%|Kc`;d8i&R2Sz=~W`vgem~{>9C-r#5^riwl2g4-eVi&QEP%crdRE)_WY!}e@uXZbOH|xxiNPpTw96^qENKsXMtB*ZoZ5H-$)b_piA!KVHY@XvMecJbkB~jUG8IQId<i7RkyfDqy_v#0D%%sKzqIqg;I0R5G?^R;+$>yu&#$A`!7EllDD1<`t{XIObi0`dH=qT!T>a8aoI7y`_~HdGNrdnMomM~N7|I;t-YVmJr^r`E=m-eqvrx!djvH}uhXLw)S&KJOzOGlNjFkWH?m3)X)_cZ0HE>65bfN<@luhp2#W?9l$ir*y0&_W*HeNf;Jo)>7zf-*y7$s0LyO+@9*PUjk@X17X8bIXI4eO{qfWs_YR6lnZd(G8Coh3rGB07qXNVF2n_-L$D7&~O%Ct-h{2j_wC&m=AVC_h`*cV{IL^)D6l!@4@Mmb+yWRF|N>JG47QyX$klj{atB12Wr-6p|#4D%;yRb6D~yN0sFP?ed$sh()5YKT-xJw!DF+}V@GlE;7m8SN*Au~kE3`A6GVTE2XCDs>}2n(wapmUI5(*WNKgrMq#AZ}U-N!KfFmc_9xF&;-T3dZn2tNZq>2#G`&?P$&QUCv_r-vd01uW<hPK9J2>OP+JlX0R*J_!D`T&60OY2I(Ww((=mydX-Tu97TH~jlynR`YKAQ@NuXsAfO%LtdLzV|?^w$o#F%f)YlNJS#45wtW%EGKtWg^YTebyj)y*XQCLx$-!j^Z6Pa>G>cTFm9cH?B@WA^xz?1Xzvt0C{RX2^rUH*0}1$%HLev3xHb^KsoRu~SBZ@-B5sfw!3Yiz}(wetz?;fF9W~`U)>MsfM6dAht$CZx=V~6VrLc;audjVN+LA36}AtbHjZakKEta#)|ohQwDdxgJ*m6%GL5+_r*~6g{byNjqZzWmvVeT(Vm}oDNFQRH1}MvC#nVU9pFyv1$=@%gv5zMST@G;b4O7e*jXeCw%_YXt@REbo9SJS?7kS;eX-Kfe3CPvXUA9CXv8hTb_~ap2-V1;1U1HK)Eq`4hvfG^!r-eX{xIlSZr*Lmt<MC%dR8Z&MQDU>UlJ#ufOq7<(lMo@!>!THXV{mAkiUsd^eg5PM57Wxf7p!@+0UFwja)8uIg^93oBWbWq@;6<q!1N0?8q=ND`Qaxe>CszJtoCWmGom_o|WRBzc9>$af&eS4?c}8qOs_~cCHqAcyWbV4<}R%bj#MJnLuL8S7H;`a^himJp0aIL#}ywz8~~+gaA6?+1x4?v6Q3}TRFM8M0e{;t2I(e@%@LgxB^p#Eu<Yx{AkpVf*?-DiNQadzLwKA&9}BZ_h$rMBkOFQB~|DQhpAM1or#5jytkR71WvQ#7W9aE<q9+#!DiQ@d+twP?>qsjPEnkuxGE*5l$n>aq@7`ujwTD*XlND|WH{%HH#)qWoE^x@BohH8>Wa(>6flMyx89QNxu8FoKt}L1!1e=N1Vh7E?U)v1icqt<KaC)n_84N6xt$uk%v3ND;uE_I&yva5<rHoUO*-9cz{a5&pylS4NNLo^p$-AiE0ISlTKoc;%f__r*l*5^rh1asRJS}4_=Oj)<5Pp1k(j7vRE<(aXfL4FT+T<6OY+H9Jm#pFE}eERo(%btQ#0BNPIkbWc7d3vngk!!T|g4qe$>r~$@qCXHCUz_6p**!nv+??2umsa(%n3UgbuR{6j?!rN?{edy2%!pfi?o9DOfUU&`qEM*Ab91Vj{A1rw$8o%fTM`(pB!bsC1|3pg0}Pgps;QS_JMKG}t)yxQ0`x&YEgg8{~S(8vwVm#&E9x<0CSm^au_$1Z_)OE~Us`M`mb=tB<9j6|r<K^mDo4*F17Ms6CcjPs&%RKc<n1DQp_|0ocf!7%c?-tEd)&^+i-g9b)zvsD%-1&Gu_Eeb40RRWYpjUyo*)Kw{avu56K5#%cJ73^x!C`{ct-^Xe_@UxsxX)yOyM5pawsmfIx#k`*t^uuV{l&crcbyIbT$(6Zca?cgC&hE+jP@FU3o`d1%&rE!>^aFeRBmBl)#xC>>x7oA^wr|Bfj_s->)Cg<6_(;%vLA%)rXtFA6JF~OtjC+sZTdh|@K;7Shq<kiKOz!CE$5^)UZxwD;%NW2!gj4U$nq}Y0dn3~uLe1B30MZf!s`2q-&Nc@8YT2|7x`}?<(^~*Y5)5)UYos9c2cp)e|-1?3=FD`M=S0voVtx7XHm7+W$HW(*n81ypEdfc_cD$JYMgJ6(FmMT_xP}gGf{OgZ=YcWltR%xE*x`L@t9xr|yU&ZRSQF-zt1gXIiqNf<X6h)B)e<uowAxtms`~Un%QCQvM0y<g^0I9zDF%9mZ$Z~k<EsB*Bp4>c)u^o>XS&F@6LV0hsPTKj=FU{PQSd(0#=c`yvJEg?}8I=YKs`n93{eOMzqx!M4F`us@Lxkt#*W~1-neQaQFD)T4EcLyKd?!g@BAbVh*JMd7`i1noO#x(Wta|&lQ0;0sE-}^v-a`usFF^n5!jW_*+gB;}>||2^&Bq;n5nEkuqEt-2ja<7vzKZ<)`EF~AASIWv=hp7N7;2;MBA0Qz@np?!HSmW*=JanP{BwF5;}sYU1p;*bkmcCXhhW}S_BG%^>C9ttPT({N-@5CjEZ&NI5VZLT0yw4(uir%I()G3~vGdj0<lBFvHSFq~xy%_5UPgkyLwgNJ_<UpDe)d4d%>cyhZ_(T(99(m2PZJQXs!L|*=L+20eFB`D+j0cklIXO6yPZc*en;(KWswnk+(T2u&oAj3JxSft3hA!sjK-6YmM(l(su&NcCb8SkF`{^>&axhTBscg~h;`FvEk-{oje6(*)R=~#p0X7)fy$0KOK=Wjo3cmYWq!Aa;{NZC37dp`sn5ckIOuT*G0Ow<ji4}3(MW%OlyvQ9iY0V(X)gN}ep~s9{sWlc1f;sL(D}Seaxu^RDz@=ul&%035eQQ<Y>C_q-I-bU^eWffBCCI#S4OURI|p^XlH-7ocA52x4XJSc)SK#&($6m}!E>|)>h7Ujo2&8cb6inZkI5j{@f|U>qer?{IaMV8<m1jCueob#@@8Iz<Djy;G2UPG>=Xu2=G0^Qq^J<Sf^d{i(hMKNOFYql%Un3N2xqaCNZVmEaj>n&G|+Rb?n93+<ES{Y@Xp}|>zO51H(bTM3^Yv-7ow)t3$5R-YE2fzw?|R5WAHZz{qDD_yPlM}Ko_%A;wnjBRZLCG_$c#+Y~jJi;>;*9Tb$T<gI#o(xY%8Wp2dw)lVKI7iaW=sIT|FKcic4}_XCY%nv=m;H%EXVjm0RB!!t-p!!e6yoFaUJ9Z$<u_o~6x-RvV|z3HyHueWB~W_Btb;$z31jk&z_A1%CBlQWv%22%^%OHIcdZ_+*d%c0&jw*ZHlkhMg5vwS+K$as#dUROyE4bc<h4LxUV^pv8_om>msD1Ht;nT8Ty5w}r4DvZHgv3SgT%-0x?hZURvH83w2YL(z?(zy&NUBb2Lwm&hkM#c;^Y&I?+m%x{Yu>gceB<U|Yn$<~rzp7T#kkxKV?5Yy>j`5Nl9LIeJWX~R%n(2`QB|9lpJM)2L)=)|0WX5c!vsTSf$qM3=CB*64>vp4J*G53{HO1m={ixmPfxPbMnLgm=JMP4QVHrvcqDQ7hAvii`PE38PWGgq*W{A}ym?vm8NnBH+U1TcHUSn!bVfV`R;3~E-CwV&5`PeH`-=q!TfU%HBgR#tlu}y-J92lg_*d9R5BzX>SE2Md^$^X$JeLRP$Z03mML!ivN=}wW&oYUQ_Q^9po@N=|WNn+LMdIfVLnAXu;@ZyZP#^u~WZO-{V6nBb*>UL8yc6c-+=MeU!5+x?QIZLXbX~bM6@sKC9SmS#}@Ch}K=}?A}=!wVK;+oVYIz5Pmr2d{5DN?%!dXWraXTD8!Vq~n`lcQJ+Wqge`Yo;PwJ&OTG93a7~Rt_W}skOlx&ghwB2vTM3v+v_E9_YZJv)x(H=|&=whlx}REvCC16IBqX*n*q6bL2>XTs3yLy87Y_tFS(qVpTzED7E!^fl&#Pjtmvwl*F2HYf2O(*b$E9n<gZsEiFL+jHAHq--2%u^UZoD%!d=|o*mR{`sdElKc?n=-1+=OBDE(2Q<7W`lVG|Slmk<!w{T4CBr~~sE%q{(Vj*ck7Jr!ZW~H@ya$HMtG892LaGM)gbx=SSYbF+~rt5SeRf%^TmnZu1qg5N?dSh)H$<b+k@wUu5E@~z?sO+Hb?s|YnDa<%fpfoG!Iz8?S6l!SsOw-s9fR0q)lUYGc(0fe7gSJ1;5ZG>pWG<2Z0LKbGQT7>P7O3{mKpMWy&-^2%BL8=%Sy?-+hUc<rD%EkbsjNn|)fk>eqgmuVrYeR3sbMw{dRd|Y!S#t(HpLO{51aj%42gsCXeu~r##1n4DmXZFy3=qhGaV1-ZKFYI$0R-CEQgV|v#)ggXUq?uiZV+)ASiSOTRH0X*i4*P=A$^(F?)tIS|Vqz6PMqt{xw@;2e_BG$mZ#7LG9<tSbx0PI5zVnbbyTGEFmsq8W@lOPNGRQ2K;i++VP|dk{%<4Cn(D}#<yU!Bbi)6K|_!Ck9r)lKI+l9mH<xXoTVBggi>N^Nio`vK`(D2T}S{n-^6<Xbax`^6=~auaxO*1^+s3IF`Oxi7Y^{26pv>!iZz{MQdXYeC8tLN4fc5Ba2OvGkf=}cd!SV)u5GoGoEQut*KxZH-2*DQpcxH73R&qA=+ZqiSu_7&N6)Y*q*8G@0Z;%94e3#eL2x5P|MhoHi|x#QCbZ^Go7Zmh+T?MRutg=h(T^O|Ej6;_Eett{O`w6ma0F9LAgkz8JhrdH_O(2=uRTVzawcS|DSNyg{yMT5-H8sWp&rv53Mb|{&o#f=*J}IP9f6|k*diuT+*!kJ-X-D*23fqSg9+jUS(WNUPv9$v>3_^!T#FM>#7)qy=GcMCbO*2)(}gHjv2hD^$I!QzI<OPjp7uS7b+fol`-Mu6#MNA1=hWX3L5520Y}lzmbfDw`I%LGdV-7Ls`DSoPN-^Sed=b?kU)LA0tzZ$7>Bl5r9wt~c5wowBtpqrk-K5>(Ht^_gP$KBO))eDF<J`}WN^zN*2eSm|G<AY?yOk^Z`Y;_xey+*GFeg)VYC~BI&Nw_aOv{9CLqMPsP4O`sGpeEn_IC4`MJ`%tz7}<yQo~m)E@Wb$`V^n2dPjyifTq>biZw;QDWBgkShl_$r7H-9A)Rw@jB?Z!r?QTifZ0q}5Yz@U_!odinIiUSk;DV=ihKr@aiLi@6>q{bnWh4j=K#j?X_Cnp$NM-(1F`|;pGT$_R}L}Tj(PjzFUA|vI9?9vEp`k@2)6A!H9B}J^2<!tk+S-jLzdY*)SO}lug530I&ucDGXziy^Z?sqZxOkRnLMZxSB~SIGsiOS9D$b8b^!@wPh0c&;L6=;EC=5k4iqyb;81EBn|th-Lj^HE#}S3g&7As*;ug>DhTNKCbKl+dmB{{Wk!)1Ql}}CE#jd7;?m2jOx^)!%zHNJCHq{M1v*~G#O?i5ulgL96_zcAiIWotXv1a)DjCaxv4I6F_63%qR0GXRPUIv#?$s^?FbJP_z1mwTPkie0<9{8?EtkwiDJ&|B&nVzGe;khPEx|#)yiDh=snSom()B*94^`uzCVo=2j#Nmc;S)!Vj=n3T|<FP!ELt;x_uFO)4pBhf=ak^OvNoPqBT5b=inbFWAn2?jb@g|}7*T*9LV+=Muhmd5!*8D1#m{9bntm@e*VcaT3eC__67Os)TWM!V_f)$qL=3Yi5fZ}Pg-^iY<>Yl8YJz33QzTP}01Mx(E>UTZ3oEqg3RCFNdsM1{_pX`c`MvlqQXpt6*GD4Q_HciY6JMJN??BIe4<0x#HQU+<nI@h$SBdw}k-Qz)=+u1ykW`@s5?o`^>7I<El(H;%vds&|vG3iPeY|MgLqLms!H=6_W82^kIQwtQ!@)$miW(`O!__{S;CwOt$ksv}C<pF_Y3<4OP;^E17)8oDggzU>B<(P)T5gj(RtZSjumOa!6(;0~zH};c&yGADi?tGgzfq>N*qQf)^W=WSKFMyd5jKzR*1kw2jpcpggSVJ6PPN$AYfh0}G)8$!}tk3uL!N(#pztiJRX1d%;E;ln(1FS>?4nr`tvu7p`u0gCGg>)H~P#;8{cDad2G^W)Ajnv0#EgGIsgkjLciz1=M%vjk8GaWJdkV<$thOT>Nx#V$*OQPLty0Imjh>B?uS_0*mW&^%X(`y(noY2R_&63ZMX`tm%#T2KD%7uB&<+2l5bp<8%L>i7Hc-+^kZ@Bqgmk)V;<RXob@6V^E+_&aC`^P)-tksP@ND*nA@e`oECuY?Xtyxv}ZLSo7o$PVkHA)WDsBZZl&F^RQlb}+ghesBp#>xWI_UuaffnUnLHOsy;#gY}^8HWLG(|j^JmaUKCd3!vD7Ew>sg{!lBOpN#i^qg8kAUs9J*lgcR*i>^_f%KAyv4jvmZgvwf=S;4DHz73Ppt?nbm&=g%m_JxOk!hLEnxy^Pg+WDhh;}*f<BfFmsBr)$_I%9bU>k|pSFD>biJUsqLa8A)NFxW+9m<a{9;5~<>TC>RsMMBt_Vvo%%V0BumE{2B$ua6AYCDN<h$(9?P1PKs2;bn4fa8A|VPd~-a~!b*MY?E_Le$VQq>2zu1rYZY1scsKB6`J?A|=afW!b-wy>1?G&%tu6xn9Mv-6%M%H2cU*Mx@J&dHA{%U*HU*sn>-b*Gi9|E?fDZsme^34X;GDMX}!aWtnjruNsIz^u5YhPTelJ44Ip%0Rb)^14;hF<tmUTLNW2(n=3=>OGavYirm|Y$%f{fLhJsboS*4Y1Kh*#Nj>A%9pr*MdlIS;<e83I2G>;4)O#EaVi>aF;sSNLX{j3Bs3aA;E*OkAyDf+tt7hS)_>`~Ix^JU`hf6}D;YEI%=|R}m)pA10<MyN-yqs*?L=f?i5SxQ<`6Af1yP|BODZEVHy2QfF2ecluu&B%^)_EMMko~2cG|9s@yQHeidC{$yPOiOUc}ET~$rPSSP1~dS9+R7hX2+fmQFRiJ#o_v0WTTG<_94a8Oe508Gtwiv(9qKsiH1=;Qj7i_yB)YMd*YRvlM=PK)C4DF97BP^7@a^-kTP=^vZw?R)TnA)H9{c2O(^&OAW8DZn{vOu`mcZdR~%oVMw<Q29W}IG7eHEr`cP@I%_7%iDY$BP8PO(p_Q-Lc!Fi~Xj2QiIhKt&EzX5zs#1WhxfSNe;?C=aGcKyYm9{E`qz@c`j^vO6q&xJJco&!kK6ALJSc8yvAQ-{qYrDAu)GuFfpR1?Lrgy}>gT@Ay|i0FB&v=A3gAEGBb2aPZ+(X0(TnfX%#Yw+#UOC<2k#4~Mq%(OkBuol5(D=b<kDaZZ79$5x$y_emXN_#KSX9)EB5>);O$o9~5gbUbylquC5*q1pX<eqTeJ6lkgNRA|_#6Q0b5WR)*ZE17i>tE-BNayiQ#Z*!A-)sVx@;1>vVcLc|U26<vCs+Oz;#Wd@7j^p-b)&uhdWp$%y!GbZ?w_h;abz*L--lAm)YLI6_0iUCBQT)u-kdrNBl5;GYCqzb(K%@my0@@X_g74RJYlaGXOBQ>lsH!!PH_Ucf&*1s9H<(Day3dE)y-~hTpg2^6Vl+#FkOzzcNak7#CQ_04$sd`D>tE*W~^yD|2LmH1q+<C#|5eopYYe%^~lmbB7D9{+MR5-EE((*u}Nmf8qLtkvB8$$R$=dUz+A|?x80PA@&ayU+rvj(fOQ6CR*kGa+x*e{){H1-{~_`WT`-vLU;`1|^t4o_)^Pm$w1v=^`r|Q^oDDu7_xO(F$R9ns8Pj>{BY`11#p2wiC=OZ>3BbQ1;F)o^+?pAg6{HhePm)5j2}d5Z3Sf(rG5DOT8)%kcT{Rqr{e^sJi|M!pfza#1J$ftYSG|tzj5hTpEhDPnDqVFMf*(P!sjF@y0(8~wLwJP5=D@c>UG;jUICL*x`9$wG!J#i5zyi%n7p|!C2~GOCsc?PiFTEB`<2OQM-R8tcAX6R;kSRyA$_gQVMU6G0b@BCAM?aTJkVEct)8&iop6im;v~nf(Jii$xDQaMNT|4T(JGf|eOvgp>HwLQB=(UB?S}_RG(annKo!5Gv7{10e2i)N?pp0k9^M-(-#(p@qwt!931OuTb_V8v!g*s$+)?7LZ8b_0;)5;@1-kcjyqa|3kH~<UHytMMQz3Hr9`>eB?+^3<QtowRO1Uw$=O~ct3zL^iAD$|OZd1P9hlsu6TT)_jOwjg>_S3_;}2hp3_vEV>KW5KbI&xwUppHuO$rzdBza!q$Ys3OOehT?sGX7VWj;{H~C=ua-M8QnzAPz;<w+@O`V$4KchWkfea!OC%g5nJ)%DAzh6SbHd=oX^N017D|MwoCwc?3F}R$Yf?(nwgbmrlgq}X=a`@Gb7E+lV)bv%$P0=63tArndvq&9^y^Xuy~^~GiH-PhDT<mq?zeyW=v^ExTVa@Ofyr{%<MEXJ<ZIMW@e_DDQRYAnwgSjrl*<dX=YlQnVM$iNi(z4%#1WM^+(OjNHZg#7*6Vc`0=E|;eJe%MDZArLHhkMv`6AJ-~QMh1Cy*~17f3NJ#?&(j<tXZz`uCzLttl5jM0d9y@C{HM~!961?I6fi{tT#H8zu+P~?n~=%VUeZ^uc5WMsm+=ZM^%vzvPkR_{)aM^k#sbG`Fiw>;M;&vnmpy?m~h&$W3YNxc~RqStge>~VN_J<oNkKG)mlx@Vm9-+fGS-loT(crOv9DODRZ0H;PuO&PTPe2d<XYNZ&Uaif{7C1$ip{vgoK)(eFzP2M?R&tfE(=HekreLOrxZx!4%Wh5~DF?UT(+6i&^b&KtZw~8ut=|SkIw+fF-Z#8{+Qt31g1kqbvNwBl>t)AdbqV#0nh(~fS7yPRSZW=Vqx5^1pQNE~da#BiYSX)Cs1Pki1m{nOOqlQ~=NUBrGwo>e}&Qwg(t#*-(-^NoT1ljGoQMYK|Br0QhU@to=6YkiLGlxvra9P9wHnPd4MFL%&HPsl+#O@3Y&O}Canx$da?=aH)q*#9x4ZVzp9w#Bt)c~XJ5johhN>P!saT?oys%?vDE>cowjR8TYWf#r)u3zS@Nya9a$$$3yOw%%|I`Cx8pqwlp6nD{JIW*tBx?ct#V3Q2HA5V<koC>6|wj=|n(G-Zr7q)7$9cFuuXwNi%OjcOY^hrbkIl^1cP^dXWp}GzPBrvf!;FJ}oJ}Q&bGkZ1C89CrBJnnz~(YCD|$j0G#Cx@f29F9J%`I&4+rJ<#BS2EQ_)~ma6+YCx7k2%}^L|kzlJC*15w-((9Ga3+B@S9h`2J*ku=*Hkkm8&E)EAS~XN$~MJ%w505M8F<1D$N0TwH|o@a33Q;SF&`seO{Tp>yQVgv&fns4avFIdwfY6p;4oU6J9kh>+E28L0CFkREE1p(RZYXmQf5fB+g+UQDFw3AWKR+($=JW556yM2tusmds$eV#)@;i$rD_Q1O)+LQzATk>6;yCV@|y05TmzF+IrFldh&qfFz9W{i<zkX>6fRWO9b3iC-zn0&GtQB_c4RlVBr!sx$Oi9W!HvLb|5FxINT>D1d}a#nUR%k2&}}?l|N?1hnv$BzSKYr5MK2*3~_p9)jdx*cK^kvV~44#Y#Y*+y)GfUvyP?)feT@1AW;>0kos4ThO6EkO8)iAQJ_b&Q%evcUnsbSS~X(G#W`S~V}w_salC!`Xv3G7?swtwfm@-DW>h&f!t{zP{on)Jy>SsS^*}qph-g7!OlNl-wO!{UDzPLJEc?Rh_A{85LbVn|OjN-%l}<$<V89;sVc-@<J(UW+#(Z&@0)n+X;%9ia9H6qW{shn1yhWSmiEc~I1LOU|k1cPlr)HHH$8F+*I-oYxk}LkWDyS%Gn17e}&h60*E!(ElC%oP20!QJ!GARaTBkA#ha$;nws?+RQ8TPo8`q&O005c$Z{yq=S)Qr3jVS>%*M@50GlDxh}C4<V5z}Mpy8GVU4T9>kf@9&a!Pv+<Z1miKnS^LjE4SY(7A?hmfBWA)cNcgQ#;D7kp8@1T@a%RghR<S1rA4$||Vr5+D#(|||d}wF_@g4lyzTdv~hmV?K#fWcU{pf3+`9-|H=gt4C*SdUcFa<L_Yr!Omhe7(`i*$dTm&zWemzMb+*XfH<{)JcjQ=eW=kVySdo}lD-!mF!WV<d5j|K#Jn+-hqHloy1B7Y&8H@cJi%^G^D5&*BghfAL;mlNgu#ys>NAv=Y>*c|avFWhe*>GR8>7^K1wiWBBl7D&q0{hk%!57w0i)GGXCNz@pbl>eGXVS>os(a46&=`}t>RrlH9G7;cV^zLld4ANSqPj28*(<5<mZ3OO|xLN!ho=L1@}ES{RsLIZXho8V1+FK8iAIw!ij1TAE<`b<KS9q(e+pdK0Vpb&?E89mHAMb6AYDn$&+o+ioiyqw097_^xfG^6-QJ+g!REQV&H6SNpk!bW;k^__j3RFwp&8IB^y2ECZvC)H5~bpJTcQ;mJxb+xkrYnkj^qb(pZWC!h8OLwQ191dMPYUgn;f&x`Cw<JbG<2+BC0Yv%|mwWXY>ayi)d-@Q88N<zl3alB}4~Hzv;h38I&`EIFwqI}g+_yn8_LIr?^Eg$#kExCk_L4K&L)nnIpewLxf%d~jpsO6P66>bsI3r%glU3qZ5AjiRGe<Ws-xli6Q@wd(s3~tEBZJVkMFgP1ZZQl_EcD1n(3XJ|m_ye<cuD5H<GzFeKoMM-iLi---#{CpX>UD1;1~x-YtQe+br%Ph!Gt19K@qSWTz7Gh8kQ1CXBKmcTiv*DTumZrXDlo+H5-YLk_-O|x$djmq*NdXx<uO-MHu`|c4RuWC)zR=p1D!PN>Us_CW|{Ja%uqtL0!MSD2oviAOEq~93L;x=i;PcETDi-=={K;TL4^PEf?E8=tGu3jW50e{4e_oIWn@x6H_F1o3#!$ftxO39y3)>=4JWWpyF9~aR_pFqIGh?)jaW~P_TShNbEa-grEiQJaVH8uZAx_a0Y7yGZ;1mw?>xl_7FsGu~D72_`gaQV|_KnXqRC-Q4L;-I=)Dn4A9;s5*@R?o8p*m!Fdz;0n96X6YsU;xIE8quTM7!AS@3H;R`sVNK!7RifP}mFe3H_MyGrQ(xM-DbdM?|Z3;>9$$x^JIDt$U>ri{%;%_AfTK}$hWry|ZnNd0crN+9nrI3V!lF=<NYQSly%GaVxK-=6JhS<jB1sW7&xR^v{AKY};a5X}T(GWthsj%&smSDMCfUd%{6ElSbJa!76^bgR+N@fj2rt~G6uTVKc*|~rD9V5#w2&9IYuhi8@!j2KH*sLpi{L(uRQAZE@A>{vL`~f_bV`7*dSagP_^F5KB1s+$f2E->RUU>@8XQcj>ZI-3(VGSfK<`<JtXUC+-E+(HI2EDZ>hd|Vv5|M*4wwVJf&-(GC$en!<NfxcNAvFCoA8?z-qKkHXCj<HNfD4vG=UW(mB17B6j`ai<y(Ey5CC>BYWRa!5nVX+N?1UYYgUBQj4em;0&~qGfa-c2cF;<U$RLSN{(s!TCSQAOfCa3Dz2PH)v3=<+0x?iStB555X$mK~1s*x7wdke>Yjqta-a2_q@T{12#J|i(7&Xn}5k<y>6h7gH&*!`cqj_lFPkven%$)MxCp+TD@W^uKJ>PBL=hOh{ON<()Ofs$%OpY9}^b0J0}-<dmH@x^zkp$7lkPfD6I&ZOH%WTJt@v~+)c_sZZv0e`mT+!;&v*Z9W&@^dpo@ySA9%bj}MBF1qgNKoS}RFmk|Ae0S;Eay+zT5#O|`_`5{jR%&7TUH+EoTVB@pI*?ec{Bt5w^z??zRnn)?mzy_`YWveJ?JrG@+jXK%!GmJ4))cdL|xOF4!Y7Owswt9ydi-(bpUlB-93GRVpes`CtCM$e3)^*uWcC;vD_Lk)Bc#uV3urnkECKk<(nsyaS%~WZ;ee`+hqzmc`#md2tn=>hz^6$1>@MBy&wd!8D`iI*b*5<2HqWN7GCxVo2w}tCHhH+$6JyCAUHlWm$tiewYggmEM7;|fKj7<Fbp4MU^`|I^`LK%Q?X5!gp%MXZm}tXbIqI*ry3eY3RLI$-ozjYs1ELPKR0p}9h15<!XD1QHB=Xgn}^rH?8=!*5>QPNP?t#pKyyJO3n%sQ#pvRI)SHD0@&#;9049SGsROpnG~;;~WHwTAsE?YMmR$uH3AW5LW8%(rVfWd@UfjD*cr#!y%vBcKI=ZpP<o7hw8ooO`Nt#IqP7REiVi6z1^s?6=4KkXUSkMMpD_dHb(;~4A`^!zt%Q&ucV?V)c)5Oz<knRcZmDwvaOIOvZYV^Z{;f`IIY=<KI4ycn@+PrV5=2%NIVv7`HhDhy>S(I$~<^Qf~){x<gF_<EiPo3XWg)~*$Ft>jDaYTvdDZJ%)A_hB{@6Q!uiWj{R>@JbfP@EP;Lo_2<F7bFKAvppthG@HWRvoY?1#)+BCR_}RQ$C=Pi^Q8!EwZfzxuLpcOS0fNkEO<0bP5Sof!smX1cnoKb!>MFZqq_NU!WMAKi0n+GZ<q;aNN~<7tjt8xQ=kBmkC3(tR<rxie;r}qMY%VTUE{&4sCjN^2<;XVI_q#+fG=Ao`ooRYcsvIWp)B#s9n46!>}fz)aas_NM40grqG&`WgJjUZ=s&#Ag)erXXb4x^E(4vQQ2~9qTFd>^8i=C*E%jVj$;xZ`La~;a<KkWI|Tb{QDGp}2~|#!NhgSGpg}Jzvr_baVXg4on;)=k!jxH-QaQSUUdk~nkh9N+S<8C&DJD@FNC-5~xt9b!B;{LXCp)Juv;DyohK>9wEe<9Tf`grx2#0a3#JYdal7?ZpemS6)2mxOvavtc}*!<rW38R5;<5<IOj;BEivPXk66h%>FItRRTZz7X7=rPBiO|W~gNRL$3rf3Gpxq2wq360vAiF{%t@C2wp%;C^K@H|jN;uWgdrYA=tF$1<$q+4vHlZ0nEWLO>ui#c2+W?kUblO}HmqJt{g36iL_gn93x!&r)lkJN`I4bN}UdASwIOd<Gd6d-Dp<h|jAb`OwWVWli;-fb!!!c+_-Zrtth$tS2KIQKo=CTd)mvF}H;?btZW_6~amY6Cf4j`4bo*?`k5UlU0pfxeUYi+o|O3~P)R&<DftEuqv9L@U2y5E@hk9gDKuuJ~m{S&twP{;p!uVSZmK(!IV@y6?IgZMmt6MGM!$-9+e3e-l+CMb?P?PEB&=8aElyy`v?dFqF3ej}xs(cN(cp=Z;to%DJ8NIl&f5YO7wICF<n9TG4&YzHlg?DKDiH&qCUYXu{(_+?tc=J)>rs7QdK|ZJE}pg#$u`c>k8ojCZ5Zzu7s<a3mK+Hv<ge&Kd-=Oif1y7^4+c->=DN2XBBGA5;fccZ1*bjCuAWv&&(b%|dvOlf&YVX<4w<1nfi(pS3O&Wi-3~M5_0G?=kVh4nD*%|BQH>*<)Fxlb9i~eCui&O4vG${Obls0GWQ0Oll|MQv3&=tpHvTS{UZjibqeWj8B+}_gokMbPsa{t}_iWm`>rq?l7^_mSOIo8qkOiP@pq|xQ(m=#E?iOMl|#zNsK<@3JOA|DaYV3iq#BJm8LkiAi?0t;j`75;^Pm1(yiE~(-lx&5D4|SLP^Y*nS4cimX1kfoj~J<{(Ji!r+rC8?B%5WhB@s_sGxj-Xmq*fdxONAtq#+8hfTHxHXE6+YomK!g#IU-=8dVSY$!rs3kw+lHPsz;9UebSy}~z4MukyLqjP}D6RE4B<#zM{9S>lqYg8iWWB~3??+3NMs0S!u@3K&xRX9lDYa`U5M!^d=y_1-$qII`>Vk(2Vof)AZW1|xF_d;uxlVj2&;Lzaj6@&V~#8l0o=Kl9$$}>%5>v}eFXqMz*PwbKB5_pcJpyOtE0~JPdZ($MB7-%F~VEl+d<vdo^;GgjB2zI5DP2vsDd1Xul6cVj8zE@NXxK#$<#S8=QOv1!eZgb6&@{#m;v^gh6ICqXhpXLLrW~ihF8Ou5Sfe34OYf+r=sVU-ObP8dIC;}i%_m7PG6g>ob!luJ4O{$|AwPJaKK<aRxqpB{ZNl&$((B)*A!poi2A`b;xI_N+?Zl0fy+dn9h)iNiSNNg#VsBNEPX<6dm9Q6ZI;u<}&o%o);;y&mqSD)e*+#Oh{#f7?!6}ZaHSL_~D{B7S_i8_yDJe~xNsw_d5D7>=oaAADgC{bIcW4XG6jWyCygwF`&x8N!sy4fW(9*V81Ju;J1qVP(cNfBmlvDK?awU#;lwM=El3h!cnWee-Lko|%sUC1O>mc?rz4p%W+7Lm(TWH_9YCNHLWlo{IgZZr#Y5e-BqP2-9)qXZkeV3^zjc$X9^fa%VhAfj2$)kB0iLc(4~U~|o*2)|OaTyW?K$VI2H=G~%?s|Q$03|)Y}=6F|mI%r+5Z_PC>a~)6hT|J%Loc|ke>6-BQKs}nYN=#h!+YFwo9VC@J84Z2NLH<MR`DImOgH6BG8*NFy@UUHSLrE7fOlxp~!u;H6!m{6Zo(P(kpY@Werbg1O8|YDEYC52p1Gr=E{PK;v>rSI1MB#kHVZE>h9`zfqvH|JpAg<xOkJA{7Ue*vQwl0L{d|iY%iK`8Z>eqL<hBlPY@fVs;b$v&{iV<lE6?*fhn#FLtwpR4ilod48MH6w02H9Q1LsbT*?jDJk@<gm84xJq|5rOpKv^7!tQHSo-Z{Z^k<3EPC8&eWPxqk-mqygFybndtwv#-mXpx_u7F<4gBRABwMJ2??E$pKX7bwP?QH8btV-LV**-90d8towt=U-@@d_^AjyTWoM_>x_&FL$i^vznL`v_*BgH&*h0ZL}^m(0QW|aJE77uG$vIE6ynX*Gb3AKVJRlxrsyLfHfPHDI+%v#=prO%nNQ{9_!c%^RFuo;GJp?tDo>2V#Y$}}IZ5$bbm#0I*it5-uWv}`DTX+c5p6~!czsB2@@q#pn*iBwrkR>+=A-TuXYjWTWI808)r}w-rZ|{FqgX9I`GKdWm~-k*io4`!`RYcb>5g4+o-sAo`$?Egb*B>g=~yv9-D7$7!#is*6&9cY8a$Wte&9GW7mw6+bG%jaZPF=J*4<E2o__BgL@NK$$MI%3i2|9&7+3u~{uOk;#Hw@|M?jzaMf)O66LU&rmNS0;Ch^zVGzR2_pf8C(C&-g4g4}5?PGHqjEdD^>>#NA=9dG3-xG4F7ckwBLY2>XhKM-PqnpENU1BrTCpXm@#iE!FTBGjd(5v(X+a2Dh60JfS#QK}{!_#RlQ76)AqmNsCa$%RIzt5^!U7U3bCoZV(JIi@!O0|vGg%54O_VB@Y}{ji!oaZEHowB}gRnscK~(cA@pso9XUlNz!G`5IsU<4lhz981oDt8X3kJ06u{&7pEiJb5_sJ7B%ruL68Xv*=Lz-^PLmOyamR0q<bFbtcrD;@7_86hqtY3FtwHOlGH(c8r=~feh*0D%;m1?8mCt?8D;#_7!xDXxk#M^ApR_jiN`Tb41CV8G5V=VSLtVXl6QL?pdXP`&WY5j0hd1px$O(PdAiFgeQ^UII$<7r)kEB(&+m^j%s*L69YX$e0qAz&89vkTKhREGRu_{q=<N7^$}}F7YoQ-c~LV8A`F@5lV!wWdP5?Epo<$aL9h4z2fy?CzxTWMwg2f)!^;7A7bBqPXP)@+gK)+gdie%0fTp525w9QPbf=_8Rp0o@-^gaVQcaK(fYon<IFtegEhW>6B!91w(!C-!_Mh={U2pfxIJX_?NhEKEh(l)#HSL`3dV)@L$c^8T8teqO*q#zuh1B&}*>b$hMlOWI<Kb4sTc*hUjLe_J<}yNKhx;(lfMsq>;N$QVxS!-(KIVM_O)1qKd>t8mCZtSPekn_c*1`-vqP1+PiT6?l&DHIJ4bWV8BnBS739BrqE2=Y=$ZvvXL1<ZwFW~S9sKIi)5-GA*qIx2GbHmyj*S!h(kZG=Q5>y+H|3i9J1m+_oQ@Sxj>`X7E6L&!4Y_50qg0|@)t4l!aK4OX<bAnHB=SO1w$V<_NCqU_hq_*1Q#@&;&x!Da*lx@z5Bv9vgyrf2WoD3AEODUPd<j4_b44R9=Gv6+IWd@4YObB6#=-f{CBoDHl?FcoxsDqvN8mR6!ijNa+99{3?C3W*a)|B}P@{paFqA0u!3dnpXDCrV9lO(3}pBcG<Oh%OL-d2MJ9PDQldKvF6gWqRy7Ly`#Z=lv=l!O#(%j_L_1D~4tw1^UrOXM=GAQKr#vCJrei`Jlh3no4_9sb!*x(ng;qXbP1S&GKdJP=`%n0N)JY{{HVRA&hoCuw)MX={b8twBvFtLq^|$Z9gbK4Q2ivq3v7EbK2J5!loi(A+!;i(OqL8P;rY*9v7mstbggXlfb>mI68YV9zKf4%QW0L}Wy*jp13V1Hfd~#t}<5Cn&pEEFX*HzUGG6p}hyX3aBBQyW9t<l6%B-M56Hw@!%kq=D0op`G~3_y8q;OjS@kW=&up`vo?TpT%Rlr&76qi1~0X#jigG?`-Q6_&Ji@*CE*|m-!<>5I2U(<7D;(g?2_mwZ_x}@Sg0Q!ySkDvlEcfkPYbJ=#VwUg$p9Xr$pnui)<;}3p&hP4$Vt`UiMPzU!RhM`dRJ6!Xt+VcRYFHG*@JoudoOUJDI)k_;%BLnf)h*L!7j=t#POjutG;U}(--4&w+KL-6w}fEbD!L;u{}(NFqUD}!E-lQp|N5n&$0Awvr1XqtR9m*0FWej2n{>b@<7oGOEx~aCEYPgH-CS3+bktakFkT<bJSrq%+f<4dKP!9yDe&Db!2yg4V-nGZ88@Rijf`&(jp*SsJE^ukPlO$eo@6rNa(;!oNIQu5}!~a?=zDqUN)14GOZ(*usPvA*wxTN(XfLDreG)uY0EToF#TL+Cl`Q-)6jP~T@yJGRzXPP&Y6QH@Ih!M6peB*0Xix*bUFL{7L5>cK7JJ+1UvW7r%`&X?t7r{NA_q&eZGjDm{1VbQCz7tla>LKaHK$+M~0(!TqTajYPD@6SlFaYaTrTY7$o&>=^q{Q;p|r6cTbMde!hqrSA}j#p$WRf_Gf(&)iyLkLJvp}XP!RJ(_KYwaVAh*oUuK*QE_&5ct!M@IN>)E!)!qV!i?$x`-<XgUwLQXJ^zI_o`w14Ju@8bew-8eY7I{&t#TXj<KN$1!6Hr$q6ET7HRk?R6r#GMh(PHm(fJoY*@FpuVh{JTxe!f&Bv8XGfR5EjNtOi-9e}GX_qvmh7v^gOthA+l`bl18wO2XpRX+AA=Z|=m-CpIeS2^re#_)1BTrAJ7rdPSct0bQbrh;f}xd{}$c$Gc9%4M%|m~gCfG$M`2`ffvF^~i*<!z19dXt)V1luXWeZ6V6|qV7wP4G=tYE7AjFJn3N8fEEp~Bpnxf!@)e?IhfUzA32!K+n+PFpFf;eIsQ;yr3d>AaS*t<LtbV5WnN`XuX6q}ud=6C=@A#gy`htdaLn@tcKb1}66wVq6(aeUJ-o^{|FYP>e8RtMK@iY;97R@AW(;s+VB2DD3M7r0L3NvZt9$U(B(5bz=E(pR>}rMkOCR%bziR#f36XcPp44eGE!}Z7Dn(%nn*WUA7=em@7wZWpntukdo%lVGx~D1eSNu~6Ko-I*Wz*%mcrw>1NoMOWe=1-o{hlLWB(W3~KeVQ7018Riycy5dlCdZm3Mp1&EAJoSj{ZvC(Mv^sF{Dp6bo=6($&+}(H&Ji&YxGx(2SgEBj#iSgjRsVK9cN^^0g9Y_B$8@5I;WZ!jtH8%jIIEn^EjuyOy?`av$JuI+(_2FqTn6;|BqC`P`My@?Me)ND56SJJ13bjzR~~v#)|egn*VQ_s^BAmJE38#CCbStRMaTjk14`G*q#+|y%kwKB2=R|5FBL!G6t?79`?kP)Dzo_QwwS^aB9AEC=6AXOxL{JHe$F;ay5(4Zz+{jNvYyilnXn-7W=Coy@#2{bo%g)J#tgK>kaXQ^7Petdb)+_9=aMQi1PE*4SeEAUg;-<8h>bY_1Kq*o?M?KiV?T`wNG&i^YK4=^<EQtoCIQ#byc7mTLPd0N;MpMw#zUn5Uj{-tO@v!63L+6tYO`mdK^H)Qtb7ottKBb*5a>c<Iz`@)HT_)YqBe<easVahKKnIs6WR~ye&8nQ3nSEm{33Wq3-#76>));1e6fj_dQ*ZnvYszx_`>-?5IUe@(!x}`8PhMW2TiYGj#QQ9g929`6|--rO})!b=_o5E-Cxp{+O2(H-B^2c*ei^=^5Y0+|xnxkR?^)-yJlB8PoHYPR?6WPYD{Bo@jw9EvFijwG^Z}LVy%GUX3l^?jNfW?y?ZvL&>tYeuk^g;9<w;IwV=yM0D4GyPjCy+QI}AKLH$8Y7OxcAl?j^n8i9SbnpuhpR?Tz9W{@GtHCG?1tI<!Qo;#>lIx8od5R=)G2yh>$PlhDwwfN2P8QYUYQD(E5D6@6F7n9~jtK2!)GP7GJ>f$=>M~4rAJKb|NQHyz*GZNR&xo6B2O-UjYtU*VpCuc8+;Xn&9?w=}rmd3$W=FY@z2ivH@hgzGoQh^WV{&ZMaRO${_zsCQKH}VNNtj9b%A6XRT9H%Z)EMT}s&i_?HjwB`=G01y)6CfGzNi(3Q>g-uo4N)syrk;tWD@7wF)B$M7*JRR%TJ73yeqM!tN+%gJWNmi5@6T5iZ&~#jzC8}68z418D?rQ$a&10#NnE37RLS|KnP}Oo?rn`@nC$+6bHBUwut=uW3Q7uUzj0F=EasXv{~#{2BH}5KRgeZ<c`GJE@x87{@66X9$pFI7;nibdnKj(wB%Gx&EL4UlL}GoX4{2Tl%T2uMkS}%I^@P%(Lo^*&s08GWtg=lTTQjd$`$!AdnC9CI>Hs2ntw|oVtOdLPSg|;qbrIGtfn#_Lo#6ZW8G!M7W~`4#B!{(95XG)PRsG6<rrx>iY-S@GGSEm^OmEB<v8d61H&;wfAcNyu&zIx-FQCRjsAzT8{=2A8zt>VHv@RzX*b$0vm5h!yRmFH%8%HM{bP1xr`_29j_k(%5xaq|t*{&QC)kbU0t`D(Xe@TLo~Tzlx!`AWi{*r?u2M@(%^GeF8(c#-n@xcml#ngoc!FPMk!b&+iH-Np84BF~gK%7k8+aWCe#<Mw-$e$AiKLe<X9v#hE-1wQU#W&f62a$AwHhKX<P?$1Z787s1=q7-Xdkim&ppI^e$8vao!wOu5MoAaz??Bo672%&ORAFCI8eo{$uz`$FKQ;ZJrpW*-tX92hBDmgFv98L_l`RwKxFzw-4s_v7L_$0J^8J$t7xDej;o625t@LJ$IH^2eue7#b>Cace9I(mb?QZ{XlS3P>>h=Mswyanae?gR`RXq`-}wvedw-$XUwG^<Z2JrQ-CtmG9sYvSO@HSTXoRM5e`gvW*KMAkShqooUQFv4uBr}0GLVm*@-a>l32iqr5UOPInyF&`a?=BpoER5d^u!L%ntmc=7TXvZn?}GlWIIu7rkzC}F#$o%&G@K~h?<PtKg;m_HNy}SRNRYQ9u#>QSk73{D?KW(Jf?%$<V90Hz_^9JJ&T-Bt4`{|ZggRFEs6Y+;<t=0BjIU~NF8d-8BuD$B1_|wvG2$0StZhkfk!RjCp1ofOk!=dT8}_ou>q5t3LY7|t^vmG*)hP*Sm0bWS3!h^*t~!Dle0T>$_X-G6z}>Iv+W*saDgrlEhml4-Hwb-L3xpYC(lcu-#vpSr&x=Vr@`cS&GU?!dkval^<173!(v<YF>B5yVQ}n<Y|^ONaVO>tvZ(=XSmfP9+!hJ!#PmJlC?DsH`eQzNw7U?K%~}T|fyWFQEK$?RMp=YTHd;8EYolu6AZ?Uq+!Nu6olu2Tt&uKh)szM-3zGr{sG20|X2S@Q&f-TvhrvmrS#c>O2Rja-oApHd#u3aM&UbPKEWohUWRy*n$r2kA^(R&zF$Y4Nn$^5r)O#Fv!Pc9Y%tr!G%<aRHW~=8muADf@n4Zn~;`0RTW*JTln8>J}gE5p_rjG)T%mYe;WT@D);ov1M1LrDLa|BESUd8^_lKl;Z?%~!PvA^w|LldS+IjSc<kuQdtdOB=}s3<dO6tPhi<)9R(cI?M2ZOf$UEoaCyhL-hvt^{LITgiGQ#z$$2#<mC_k>WI8e$6=|qI+LC&%J-o{ba~MP1K$UpJI+&usl&SC-F+j|J7(NtWHY~tZfb~O>5~UbU}J~XI5Z&9tjOaNt`W<2g9T?UpTNzlFN4^x9U#ftLkor;^~~6;lkM^JZ|tb#Og6~Hd+soBz7yX%d;9<4r<&W#CwwU=?MZ_fV>1`C*MR3o(%=6Phx#hv}2_e%9KWs)ORzY1Evp1az|$mbOP*uBgVW&)|Psy6LPg9LKdCf>5;|+a)z!Z!bGAM`}V}X&e6AwrklFo(LJzyGt>QD>R2&0eQFR!9l`u5s-?>!bHu2$HG(3h+6M2-5ZP{^EQ2)d$<gI7rho5K#e)!I?LB3kw=>b(l!?tQR!s&H5doPrNMbj9wbUdHN*cA}GrrALvK*%}SZl$MsS#!Gk}}$;eWn<wbpO%lZb@Y@_(Zf7B796@v|ElDs>b93zf1Il;1w(JyF1|(+lW9lq<Sqx_>%09E=JX;P$?z<_dk~%W|kdxmL0qh>nUGFMWids4l5cpD6$0#9nzaXL3kC9StrPT&k4dc7FcNZ9gIl8H7+A!8OKqZeTjD35rT-swbxJT0*6{3kH}_A?RIgWAZJiLExjd2)-hvOF<Y$ylB^JB*>Jb7BHe*wU_#+U1EZkJHsPOU&EcLz8R)^R0Kf2~cjK|TPTB=eEUA&Rp{ut7&DxF&f*cPL{UqJf2x)dlbO?ZtQ_Y<*G8&4C7$Ok%mWWHX6Hm9T4twk$eA;6xCm>Pe7HVD|FdGbcd?h@c04yY4;YV_#HEU&@FUSibm&a_!&bnFxC;EA>QvSoFDS92{_h4Y@elCZem`XjRky8fc2@px<8_1jXjgIfc97wKv#xbE+v^{YXm^q4*Qx~y3HCyA^Fn=uK1E<%oB0jKVS@G2W=wq^VM2J}pRH;I))EYnd{{|y4y-tu+-rewNNV<OTZoP~3&0C7?5LwRZC1v|E-(Geyf5IJjZ=v+SX0_P@Y_p!QM@#kR%Xe$uTfu`IQz6Y9qqY9=r)5KMROMJ4LyMZPCrGp^1NE&|FuaIvV*Vv3AYEv=q{p<OIsrTC8fc|@=WMC&QiyW$`YQ5#*7wcwPd=IW?sPXR(VkBmY{-wr{zibBVm2whQ~WPOXf-BpC(3hrUh<RMjh-*&IdPWDewPAY*}saV*)c9TKp`4TDZ!^L-}Mo=<8L%G0tP&T+qcC_Aj<k2cNvseFpMT#kyvJl5XgRsUC6Z^R{S?}Qpi_5#opj)n;{XIAJY7hV{4iLk4!q~eNeN0^T-KOPW7PkrN_^w7mR$H_AcouB^sPwB|Qohjp|{O2NCY>6ZV)i4b7Trf?*4YI-!dqrJ>j;@Lnf|s|Nr$TEDs&QmVEAn;g1m$?)DE^>s5x^au(C*s=I`0;>k81wfCvZSbjzyxduoCkjpE7MiMUkOCS{#=gcJV}S1Urg&W)>rZ%97&TEzw21*lJvoftX%cek=rm(Mot|&a8Z}ZIn*GQRc=~GVnP?(p4<a#lq&o1(NKFoblHsgM)cm&LeVQPKy(WhA9cc{mHHu)qm@2uXh&DM^<ql|-J@!LW7D$mdBQ#)*vY<66iKM%Tq@S=Rg&m)sHNYGp9>Nma>N%#GNIAA6?a1GVgM)gnMKZ5z=xg@#gZq6txYv>7kc#7e{(01^TjL#bYC-cXw%R-kl*ux_*qQ?j#46x^X`q-Z6IBRRHKO%#S(JSOC03_$*a5muo5upG7FvSH6DcclXjhMmHMe(R`=2urH8Tq4w-}~8=%%#jnN0`=QA#EJS8*W3=4Fbs#)vA!j@+(jf`4LK{qRtNB?tAlK61P)&se6&<P}zQx%r*RL+~XEM!?B(k7@XuG4C9whV)lc0`o*NANi&x5<`=X!vB%jJcjap#7lJ*fh$5y$svB*WaP!5O>O_<_7HB#;(m#ql)fsQ2f__IsKp=<;YoKCyKyGDS076ynj^_G(gL!Z6<JCnT7seXo2SW=o$+)V;2wbt5hW&<-_Fwo*B7@UXbU#k1*S8Q_j4d?cw&Grorn~PP!X|l{%`TLUglIOJ|0S}q#DHS#Dut$A&N<E20sT*T^CAs1aCa`mkx<Z`;=;P+PQ0ZeKSW$^?0Gm=+E?*ngls>C?t4&RxYcO=a1)2HKRXBQouCrG$AF@XJWTSI=VUEN`BnVZP<gtLIcaE>6khP8+b-UQ9;TalE|-#)DCu2vnNIjaJV{0oLWmGVNin@0Y4~ljO;iZv7Q~R-IgL<%5O~}$A>)5uJ;kennzjn7}xesKlxukJ*nAa%e&|vZ4bJH5@lTxrfw6f-nDgxe3?r)lGIVliHYi(-*fmByL|KRWPS`ZM@OL<i6aBxJ<Mu`kN4=3V#g<#QK-VqfRC~Z^Nb$TN17mwUsidJGeN7E(Mb~mx;l<|G#?R^(Oc4&`*W4ts>32^jyNr%)ZDcz>aJqBn#N0$y<{c#)%G#$Fu_c7fU2H7I=DrObOw*Rgv9{6LXS2kv@;~A&P?~36JByuR?i9^T^XK8X~AU?J_$d|i}jeAC#QvN*pKJ^ZY!Rqj<@Y8z|HenV54i!P!jVcM20=cGf@w+Q*(xkRCL`LRIcz6<QjByo^mQYzik9pEA*KvZjPJ~TzERk&vj+Dh?k%i-G$QKRmYs)DZz$}`Mce4L!rlh`=fmyVWv1fWybfj4p|~H;Cx~?wg@EKR5F}Wu%UC0jGb8P_qQmmJi+ExT+_q0*x{*6r#72Y`^}VvJF2bC1jd+Sz(w$2({7gpz$t=Ij`>JNc=3QT&gev;w~n$h$F3TWP}6>Kd&-QYxO^b_YU#!v`?)*}JexJoW;1gu`SWK6&MFc%e_)u`gCc9Y97XV?=<2X$D>9cqJ<6%9oX+U_&=3pHle5-Zcn1_YR|LuW6dBTjR;WsP<mPF>JF3w1yaBwRH(f^rdOT?>PulQ2GaWC6mZteD#Sr=Ocml)m_!>fMOee%{*%JKtEd1;^RM^WJ*kcM9Qym}!H*)Z$VHd+osF&o?5z2m;AzSJX?x}djT4+N08^Z56lGDxk9fW>#)W>I|Sk0Tw;DF;R$c*Q)qwN?D$oZD+h$8U|+)yenbU7%R0q&@qBru9uzw^n+Q={@NL1csl@j0ncr;q<0sa#vAXM)rC_8BELkPUmtTxlM1N01pgic2)Lsp%Bd!pCLel_dwq1>%hxdao?RngCFA8t1K47`w;`vHe&|x-0LovrW6<@lYj5IjHJ;)NFh17ndi7B{k1_h~PF+JqZC##5&F7+GCts@v%Ox=9_rS%=O~RQ`Vt>iw(83fL*}gCnm^@Fs;RdJ6SX;LFtUKs4JA{4#$Z;Y?70eAVQ=Ib?ibNyHJGr2Ia#vy&6KKJw-1}CxBM9I`n;0)6*P%%uMi1j%KH(c^;WO88W$^WO8fvkl0{Gto@0cwoDJiM)FVIg-TZ`mOR%yw%a6!!p#^Ufc|Plt8YA*cqGkp^=+y)VZv0B5ef*DqNv_lfO`-+62=45B&Zo6VTv+m=nJT?mKIGA1EStNL%79^i{Jf7WD0XAFv%B*FlJiIV)1wyCWoDnWuSSkEcu#|r4f$0x|g4Wsi_266|dpJP3e&4>CI5;8i8=}oKF-?EpCe&fHn_^4H0wP>@qFQHN?dpqk%Le@kVPWXZXBNQ5*r+qKH5>sv0IpV51Vtq^S128E<wOqj1SgXAT77RA`ETiO;OPQS3Q`y66A4yaKZfEyC>>gjqa;y5#)=fWVv+N_O4w*GV%BtW@)i*pYk!nhL|Tdx|CJ$)?yGUufhr6YT2Rgm>%Bbvsq=4*h4J{9@oXStLSfSeO>1h?%U$6nElOiu+v{?PhH`G+qgth{hf=3Q?zvCBXp))|+T<s1J$gprZ(%e0W$<5yf$f(T|)(G^|P3RYj%-CSEYgoq<fwZN!OS*Wop_wAEM1AKP5zbsiyYifi!j$21UYMke$+X1j;Y*iP;+NW(elVT|O=22niB*mA{)`56@RjF}V{_7k&TYBX+vHJcGoi%ckqV1l5V1^?I48UHVP@7XMAwq}L>6+l9OR1Mo32n8}A@4cA_1tTP32Qv)r*DK$(*0Y{G)s@|SC6Gdj`EqOD>Qi|#^WA$tZkbqcp#Mt!S<gR4mqAmxVZvEU0HK9yf3Wr~%!X-}Ga%s~_9oRZ>nfzx>+g1C<?1ZF-YxT@haKGP8AO8Ib9}?HrG8_F`Z<M7c#EySd%jJrUiqVn*!BF^s_&n#_dG>u0l(g#1cF~%RszBgF9FZ^b)WI=jsDF=7+DstMR@EIueAi}-`}WTe#MSxMEK7^|Ato#r_6o*M!+YoWg8j?rqaUG)w70b-(YIZO!ba%(ub6&Sw#lvACR`K<_l9zRP3~y<4Cc@{D_E?Yo%4_l+<{cCJuf|g2h=!Gf&<yq0@&hM2)}e0t7|Mfb0balm3g>c}(~XlN^c~01t;5O&4}cIRTp4ED=WbgrM4^8nyqhT+LR}vVF1|OeIj8N|ZPVz0PiP6s8iir(Go`3N$lZR@<R=oUXj%1}KtYQt*fa@TJN8foT36hKPbFQgU!wf2)tw#OJw-+Zw3;2d3AAZ_w;=d{cL%e;d*18X<DogEOcO-}=@f?Q4;S%Npu+(8I5}tG5$#@}>NtMk`3xg`NN8xi(p!z5Xr7Qm^a1hhsP=3a^AfJg)g|98K+SEab29oL9}Crf#5TD8(D->2az`YF#EGPiKoA&8Nx|FT5}Dd7fLGW%qNl@P2x38+l2+wu)8{^N6#}*B8U1^k4xv&wUzyGW~si#|kV!wW)O#%$|%Vq{k@U=zlkJ2{z)j>7BwNUAb0_R*9*{&|F5q#XiZ<S&%0%;;}$PE=)VL%;o1*f`JC87z+;KXI1;J=q5sttZ#P&l>H_{1>_Rpa+}AytoB49?*;_-T%ri%<Of4gO?tP-yEhfmuR9F1;H8@<TB$!T6Rd_`*$5k6YFaY`qDv{LoqW-igHeqxTN)0mlp;vypp^qxI#~;v@i#u@SOi$JHHziQB|ENIGNC6$`zHI!e)L3MaH%ZbEo8#ETOzw#x*N0B+U`e#-^C}w9tzJSdqgGhi9^HKYi;@Jw<8_;5xKI4Mb#HCt4=Oiq1y2|T6@FILA*&Gq-{ZG_I!yzA%x~eRyl@q&CyLm5^(#iUANt?)8yn_|EbObg`T}45oP4?HaqN^*!J{hA7+uuy#4JURD;<W6LPLW7}T<!F?{K?oVg@mq38Iw8Cx$3)iI0#1vPtwfJd+!zpZS|E%i1%u*Ny-2g$Is5`XaTZAJ+2)Cv{;B`aGGP@(S@(t>}}XW*$I-_Jm*4{JGcS>wG^Mz|)27TLT6Odw!$((ju2^`2$|Z(C-9-c2ttblE7JPoX|7M~Xs2jo`Sj=HUa3Y&m(N(j1vF>==S+f*pKM2p3R&wW+<%kGqX#KPH2aS{O_mmgk8Y#+TB&Qncm%64{C%F5?J5Lw0y%vsM=T%N0y4XB4j-elIt<)=U~TzZ=TnjJQD7O#J;Yd44Il)e~n3eZ&?MeonLE5B~j)-N$>LBl|eT-R7vYKY1;&rT*5(Ek*ay8#t2S&QxzHGJtmA9%4%!Zz+&#&h+-<mZJ6Q@t)hp^~9FC-baumn~`&T(HWQfOqwBs3C}OS+US)n9&M=;TMB6NDSMh0zxY@p1uJf<<xRD{sjRGjEn|dl2%8GDh8~nJZK@la3coIP)y@4ga=E>nmP;p!dHIsjuHyc&7MXSxJ;ZE!qg}Pv`>xtbCtnK&yVnPu@uYV249Qo6mS|VSuP*t+dg-BoR7W78B<J|#ucSUUm61=jD&%UEqFsx+RA65H`TU#brGJ{LH-CDiU!3{8k}y@CKRqvmE%~fC#QAAyu|-CQ4<NC8DxM!VKU&jOrJPTN&G=a&9d%xM<!JY0-y|CyE#}aFdI;@XpvOuO^wlfxu3UC+y^Y6cZ|V+W@8u~4@O)n9N)w7#UB*;|UKcT))G^+9jQ86y{@Wk3BhZN0i=GDZA-B~lV#yk8m#@q2x{7H|JIy0ehIHG6gqc~O35+UGDli-w4ZfqHJP+hLhB-xI@vOd=&uZZl6^2nd6W5XRI&!Y_7CHaU$7?SAa_8{{dwv+RZ@kItJH9z)w~X2QJ!b#iM6-YQn>iTDPP{V7k#NkGnWTNND{V}&?=J{n3q=niK9xz{%p`4YgnqEn$GS49Y`HYvi4{6)GonF|J`$U`Gu51yyyjelf+;l}y6sxSR_kak>?yjPY(Rea!Ews4-d;BwkRKjYJ$`tqWJ^q>1;TU^kuq%p%+pysV}~phv*eX{GLRf(0?cP|B%Pu6yJ!?P!>N{P$8cCA|8WDe*O!+_^H!XNXGMX7;XnCbVB;vos%Ax#mW?0uGT1c&x>i2IH+nyC43=TxP4NTftwTB_p^kv<Cm)1i%N76#BrpAD<g#+vb7>znXd1`T*yBl8?-EqJSQ?@P%F_@P&v~|7@@7yo`PTWoX(of+RSbZWquw;L6_OKLf>p|yAdMT{jF)K=)DUE)v~92i>qnYUp)zNqm>y24Dm>pn4C%ncme7yNrk~%H&y`wywf?AVYH5#6DFRkdJ<g#T3@E0Agq=2>qP5y}i-JH-mRKd~NA6&DAZWq0{5XjstJxdmvfl)lUn9<HVqHo$4RB#)LBa?34!S~<lZoVVy6gMCwI8RuzPPv3-R7dT)vWX9Tb%rZ&s~J<jINxa?l*9J{T*)Op0{!HZQLzm0wnd%Z{wCFes5XVe+SuFR(p-QzPPTZ@%b<|Pj!7yaOrhiZ#N0q*LD4LT`vz#*Y^>ax$A~k+@N$koZgDVL-E+4#*6ec{G$MgLe0qyI^#-Xi;S+rv}4U_d>y$#M{dxO8}w%-er{&;#s0;X_&xskL5Z&o+Py)0ZqV_zLI2*zQ6d6}gx*T1LKELBCy8e8>GMr-2!*1j1|F6j=^2v$T~4Y^*t%z6Tf++R>KI3XH}s{rcejF+kZ4D>k%u%@Q0?Gw-0-aECv7#JPT&YA2fOu&fnCPHTB3#kj$jydyHg1RYx(2rutS*B&oHppa|xb4o~V{N3mUAvOs6Fo*gqToGDo*nn=+ZA3lh#WlpjmV13x|~4=pJV<%g7qo|K1e$^)O{OiMvT0%7xgk7Mc{(AW7La-=v{Y)PCUeu1Nw8XY1r8ZgbNCE+4H;UX(`FZ<R)!L~%fCN}RTWRr;5?)fxaMrobS@mh0trHYg|V~{*Nh=VD-KQ7U09H5!`P|bWWN>3F}f@NFa^_n**&>imCC!u5u1pD_tolsJyrpUWG<}Hu;TS#hOJImb|oFR6I6(ZSL9?5;;K<7BBh{#}J6K-2_8bohMhtr*NJP<*)rJ(}+ZF<$a#W6#urJ)p6&`09;c>RF@%GYrq$fB61(5*Ma%71{4NNo??N#yjAvQUz;P?NGSOj+2bEHq1x<&76cR-!Ddpe#&-ioa48x+n`xl!fN&E(mBb0{<x%;hQUpYYgb7#(mGChcrizqcWnKGh!EO7BV%@o=-c%W3*d5s_)S%(SrZ&>BwwZwc~1G1jbTIZ7o1$$P)zILcLwASk(plYi`p+MMRkK5t%N7{K^YwXJ=i+s++{B^CLD@N!lQr_X$<2BWF-8@RxD-bcbkc#xe|5+m_#65w^Rn>Nr!nA>T-aDN6(KI&8TLW(Ot&T+O^x!l#bHISItwzBXFqYscbDGBCk7l3(pIk(GY;#BIdW!yWSvJ_79#Z73B6q??!AHBTw56Lq5Z_GE6k;(vYWiE3q^834}_1xOF7l3ZqL$VaqqF^T=D2DJRfqPio{Qc|wQY)a~<JwT=~b+AG56tXhl%Q4AWGO0LvEWd#i(0)b=n1Q+2%cOv9Qh?dTa<C7B;%*!Co}RZgKpLEdc9Q~HkOKJ2elsaxB+6ob2d$`iXGfa$E2Mz(8%Y6guzIVHMZBKYf+wtg8DlMkR|{&BVD&xG)Fol{$FTZi%+~n|tDoBd`|g#!NA@t(zIZhay0<sswdYzf__>5=0*MLx|GNPDlK}e`4?=Ty0_=AJ>;*^sho1nm#EGlc9HGob32#oJk?u+EyLbsaGfC!I3egR{6norXt0Q#D6tBq08z;HT?A05{Gr)YKuG;%+iPhba?dR90sLH+ExNhZVB~}dh*@8ebkwJx_rg?tP2z89(W@^PIc*!SAWwz<klA12fZ~}H+hvi#FFs1+Slamnd(Uw;#?@AKEob=xs#r1KEU|F4#5Z4~ofxwd}-#u2gEMfvYVbY2q3bqt5dlJ(4_JU~}@V~7berX6dHFk@^MGtWXFQ}tBVs%2Z^M*PSr@tkp!%UD`+!c@j?Uoy0glB)u1xbk~`9|Hp@x)a6?8pSrlUu%ln|HKf+svLZO*?TP9bd`UK<-+dTeEh-DU#L{ut&V7AVNLO(UyS|o~(pLpa|;o!f@2+<DNFVA^{eYVx|*nRO3Q$Ld3Hs5l5(HONjx%ERloaQWbh#*wC~iJbF~58*i8FloZ(^_F?jCJ0V3R9>y`d0l7c~U8(=I;Pj&nBs`uCsu4m*{98(;y5T-++#T%u4q+sDr7jCqY+v7}B^oD#ZpmfM_}dcN*fZ!(M_L9f%5@+>OYS9WrebI#qcY1U<eIF|t{b+}WOU^k*p+FufoW<i<4PNbfk`}Sq%LIQI_t`tYPsaRZVGUQsAaJt$XnBst<W1gE-+B8bg6C7Jj7<gUwZ<{x^X$|3u!Rxnu0nZBPByP{G`~G2m4~*l38M*>@H5=vMV8?V+~xS@-y^nDGHAx)MT8!q7}oTWODt<T5IX}$JyYtb}(xzkO2v1!$m+*U8DwWnC05C>A>Sg4~ymtS-QPsHXdOgU&|Vu&?-iUt7Y8xB)_4p`mk9MR{qh)G3N^Lp0~^V3Z=jG%}v3YyPib}6!j3S8*Zcb=vt>Yoif}TsjjFLUspgu>}-Gl6tpa*`nKc`fKT$il)y^;vJ7T)I74&Q%@x?8&w4D+x{cx6fxPAIPFPN&a%zZl$biK8X)%e<{@0wiwiIRciR{*k%Kr59hg#wApxi40HdZ|Nv|x(cK=8H_(oN5+IHgXxlZYjj2&wO5lm~dh-SS7Dhauf`S=6v^ULQ<7pZ7p?h;>p?dGouZfrW`U7BZQ6D;-NuZC_<Oiy-&-k9pBIcsZ=d?1GFYp2W05?@R2bs617dXMc_wgPHM)^6_=4fk^j2g#G;|0n35L_T-|+$z_$_`kRZg1}8uimyj~3Y3tbI-cTwr$Yo#%&<*A$Z0M$#?%d)=Rpnb%f8S8!vnk;ds_?LO55EiSHA`9RR`-~qzKtpR+nC}Xf7&|F-c_$nO*gco@v_d$otQ(F^L?odFJl~1Dc0)jELufc@RjZto8`M@x9j^8xA4CI$w!&i+T-oo=AlKY-vW^Tyh#qRr@t$|>-;45>rx-8`$J9lG6~ORmRu~|3|k=bgI0BALze>*Qih+)uIK9#Kd_hp=~MsHk3*%OvF@K*JN}GuUwxMw68*YHOAUaP7Av6L^uGaWaPI90$a<dFnh#>$_=#0)31DPa(o8%Iv8db>`OJIngt6w=r7%q`k{O2UWogQ;%kiIm`p)haaq6+suJROR(*5{_RVl@{;O{i)Y^n!0hG1@e3+DzT8&fyI++d(eCYTnFEX|a>ayTmrOZJe;aM|wgW!X3IW?eYE2WGaE)z?7P3VKz#SN^-|zpL>tK?D(-e}7AkeKdvQ?Nrk>z+RbAsFB9@6l$9FJnvhbkodSyxM2Lg_uGyEB$KhHxD2@=R^093w`r41v8Hq;Gt>9{rRD9;Wp{cISB;tfn(0j!&)vKXZKb=uE@k6!ysI9{T~v}IrV&bL>Ng4vzn(6weIKopqfa7X;s?}N-Rop#4^qyKYlsE%^BkoeKLlia+DX(m0VMNAGl>RBPhQ+gJW-X9b;MwyOl@IpbDV{L{!tcF*Z^bp_DwQL^>VFTdRD+jzF18+m)}<rsSC)wzGZ)=<(!g}{b|};mx6j%5O`myEIZ@tvb%0(8)t=B8^?*)wO%#=Q>rD!H=Uh~W}Q>#DZ{p3!%6>G=?WcajVi$0@)81{cpBvwAp$IqIAvRg2=Id85RGKE^hCtOY+EynZw%xdHwr_Ga(w~`g!)}Ga>5DYTVo=6%H8E4+sFV#2TWjxRF)=DH*j_6`w)EEqZ}R{iE`2(Faeq~z@L>}0GpeE^59=4Bb_(S`c6{&O+Pa*&Y4<*sLmV|ZMR{a44NEas3U(jY7CdSQs!NrP@bZxUC!LFOwc5;SVZ@5vVx#KJhcnhWewX2yo*U30qloF0yy#E@s5e2Cpo{_`Fl01m(u8v0w=s-`G8h(0d9b0Bnu4qe&TK?8QU=7*>=t5*Ny`mMf?d)JQG=#4^X#F18&_+NIqC|PzrWixrMt3x>+rCv&32sKKf^%faQD`S8kl_cR8P|F^Zf90Y^&iIU!2K;OL;%k5jx7R|{m~We3H?OL^F_v3>J})ckd#45B=E3D+6g1`@eYq~d_L(LUZ6gEjsb@yAbMU`&HE=9{VG35i{_RuxXbcuu#K)@*#%x?59CRo)C9V547!d#&ssqR{K2cBL~FptaI%Fx*Fsu$jtn%Y3+Dl%vL86mUENgQTe{{+5O=TvqE{&Srs|*|VS=t~h4i1$6o$fMnY>Y92!?X!}Dc3-<7;z0as$p{4&8h%_EOuxwUMW>+<bhc-IMzn57V^4Y00yLN+(@*kj5F+pALE872nBE_r%Z$;GMZ8k}_tUOsx%<@P=vDarH^37do>0!k0V8uiymNVh>^c^@cWDh&K>MIvwC&K_0@@wdV#0q@*S_2qzspZ^krQ2;W#|ip2oOh)1gV5xd+!1-+++ihlz1s3j0A^~;+uBQRI?!^KJ?2T<H8^3dbds}lsE)@mmIE`zR#VjD8huFjFkl*#aYOxbc={n?4um?`Kt&g+S?4Tt&{iM^sgG40sU?|nLW9Gp0<<u~*tmbrNbojOpLB)NMSvEWBHVDv6T)ZM>3cjU^B6_V89Z!4Thwuc3Zdi+6h{rU#~OOhp;!__)?i>oTRAWTA>A<4&J6YNS~Y#(*9#u`cq5PnVP|@_GP@67jh^T5JZ8iMO@l5{e6mmAtoW;LFrGU*`k1a(TddhGmZMY1Kx~5sY%$9Ov{+9I);v8<mL`WIw0|+Z;&n?B{W6Y-oocX)<mkNI;Kq$ULc~uka^ga!)dHKKb?Gn%yan6zY~GvX){}7EmzB9BmkuBXr!vGwI;!+-&Au*gmuh8boXk@KK_JR8X5q)sP)?Y7^{AWB0sbv4UW%j2Y=$w@{uuy5C0>Xh@{*~+PULsKOZG1Fnegpkf8SI^Qv6sy3?=!uu&Ge|cncagmm}kcZ%NVx6+d>yk8O`Mc<wT6oc9$22wrKJnuS}MBuM+-t(j(0(_X_g6|HGNO7n?n%>jj)nZi)bxw&MhYRuHuG+10d-XKrXR{+#3>51$hwel7b1;m6>DgbqJIppQpt&ho=v2B+}>XW+2)q!GI+)2!)YMJpt6O3ZQJ!d|o?sV(_>&(t@5TMqY@{*kfo>@r%)7R3MjVBcSV3mBuUTXxxmC#Cg`f9k;$7c+hWox?tTVEJ|RoVvcE7??bb64>qZ%alvc&5B9pBF%t#QfWL7ngf_cvcl8@y_SR<}`^f-7@LN@FKAdO3KmI@8}4G%}nFE`bzl%Tr0dr@$e+wWk*%U!E5}hJS(PkwHOEGmkZyno^fzT93<}SNnj|FggCgogGUNCe29Zxad0XQs&IeZX(6W6H1jJO@CCSLOL&MJFUP@~aj-fL)({P+k+@}%B^gr{duop%7#se>YVIE4jg;pohIyWUA#rdx4qBpkTFi2p`^X^0;8%>=FA3l$y?MLz0hXUe6P?oLJx-)30Lu+$TCs}S1Bl_YDEV=T(r*7wYq6ZrBc_8$^9Z`D`#1tG)~0D_t=rZYAb~z?)<()&;}z4Q0^tu--a&TI<sC%KTDN~t&vq(*8wFzeNcdXM_D@j?l`FZGrt!2c<zhLBTy{|iW+0I10J}Y;6p(D0&c`=?Tu{kU1%>6Ynx>Y`vg*DsaILJ5SuPWz9=vI0OoKSz5rjpl!2<}agg0Ao&t|{YnB%{P@j`JV+Hpg3ZXCAc&rmr~XG`6<W`XmF>eXZexwm+HL$R53c#M?Rd>oQdhHZ$LZiUkh(<VAxgy|z&a{!6ZqRV8rWyxv4JOjcmr&*@b>2M|q2WZ6}Ga%$iMXR|UL$)PW)roYYrR2uDlI6R%u2nr~MZ27x$z~U-9!!Z-bOB@@<rwq`3!8bBsA$^CW*7RFGDI(tO+d*^OLQYC4~ycN3BYz^4Hrvz>#p$T!f0|8xBTQ=2?scK8`B9)=DU{GkxA~m&F)B>-D(qJzQT+fc2!Fq^X=f?U_%oX{yauj(eW7Vin&rzCYuO^NTa?Hz!eFL6dGzUZ_!)gS^jc9Z&ID6J&{OBGCYrsVv>G1DXeZE(*XTComZ(2@b>W?E`lsr1iY88S!WFG%a1z%Yr-!<mJFrQ^(fVb?aa_h96-LW8LkICJs6t#_uH*ovwq*)pDp6g)&O!`<y%-XEWx)*mSW4ecAD|Hz*8ZHx2|tuH~=AIDk<ksE%(QKhmT-P1A+yC9g)J4X)#=^D12N;DD0D-I$%AWV+8fW?%@^IdkldqEd@v96#SUz5;uvJ)zF0ls#<fhaf4_?l#8IG#ekQkW(cnT{c#{{BRq7~yiy$7_3KilmV~e?6KH@N6yne_IBMRW&&}Hwg(%#-2QT8`F$gk7;u5K=!1sWpOIK3=!UY~Ff~fMO85NCPPLL&WFX?-)@&v&)_m>)7FfAjb{?2%G_^?vNMXRj1mnPIGnqnIDz+k>RbduJ(EJMqDnv{EpmD4VVuqC#&L)sr2lcbB`Cd?}DIJRa<^pz0%imIW4<$>0YsEPdR#y{HO(>2XbbAJu2#&n_Jtn1pfx<qctdD#d`EI-qVo;rYu!^U>BI6Ow=8sdmlRN}dY`!iW$Pl^JC)A;I@&`OQ}UHPE(r^Kqb3x9o+UL*XE30esJH)iv*Rw<gYy^iS+t%}h&i<TR;w<!o^^wJHj)>Q(hEKkd~4*J^|kBZeZq(><-t&ne@6h(B%drj|c3ML^T*KiL(nDzFtS13r2&o4IHSC13Rn{3~b24}5gh0xqI8%6@r6NpVSjumFM$MDqIj2kvZ$5g9}Tt2)cI@UIC?4J<_-`t-UQ1&EH7G7jB1%)pCFxFi3l;KMkTGHFZU*SNSeUHe+vNY*WRYQFs&z7a4S3vrYjq|o0IhLtIZ1sE`;dvzAGwhG(slQS6Qf9%D7pc!F^$biv`BX^=@PkmZkE2z$1C+|q0mT7&=7yT<&Ge&r#*_ja^Vk4sO1}H#aQ5VI_Iin&SLyFt3$VMb$G+c8+vXaaNcp=mm#zWTP=^oo_uDePkj8c}9%(};W3`!x8$#o@3wJ*DWnCGfLCQ$t({{!{2sRQ8b#Ze^HD=qbsiAvK4Pfhb8)2<6A%Ns>ZUwiel!W+F_hYBa3PP0G95N}TlR&q19iD6p*#dTau`?J3P`y>L64=;9LVT?&Cn{jip61MoWw{C|^Q*7(u&~P#b8~qPhFn7^gpnwO6~C9(ZpS?Ao;9fy7~pJ4PW3d79T=ykz}oD&iit5nbhr$JvRk&9E5YH%waJ{mys<b%K~jTiD%uY5vQ^tY!Bzr?Re>f<JR;mgD6EdjA|>ME7JES)BT(G3dSe_}T70-MJ)CK>|Is5^XQRVxM^Vq3dB)p~s$eG5tZ{!ehuP5<YewsG1nO&S+pJM?C@qF$(vPq_gc5c%kMy%(!<uZ%MiXAYZM&$o<>t{B281UvB10fiTh_9b8!q%kSg|j2C>St!jnk(kEq&OTfdeb=eo!Rv*3s3%=Rx^Zo0Oi1FTG}s&o@tQU2n#vPf1j?n8yPyqP7Aj`j)7ebr@21f(a33krdCc;^as#Dv<`!){^bfjf#@h%C@pa&+kEHZ_49fw$YO?AQS{@Qi=E<FVQ*^b`-(8+CQZlU?xs~cg#oD(3|01^5w(c(d^t<D-NqAPO<}KM+@#@bhO0YaLuz^WRx6f4%Qq5dk)H`I%<C+=_>Q>;(h+ppa1cH`ky7yGgGW5R&O4vHTnn)LxwVA)>SQs$>_MFt6gK>%iKp#Slgm}OR@B!Tcn0wqY_ae-!Ct(OH}HmzujS-hqtGUcNmD_+HppZxXRw~1)GBS3^J*IJJg_i;>d{}>JjEw%oh;38E27ym2^TYX@FIFQnoE%TZ;v3la_ofUrSWLvl*_HVUDoo-#$OMEnWgv%17h{`hZu5o?44m01w>j`S7-WZOIwA1QAKEcSTpO*LxP+LWtvMLG_?Vvb0E+6Ce9^M^Gi`6>EyFofDQWY$w0s)(T+245+Na!}!+2(o7B1(D`^RT3iv_cn_dEt`b6>AEZGQsf}^z0aypnrb@l2L=_beR*#%^5=G>o72VtwRFf4$kyYNDE0~T1g=WT}18K?C53jC&j(xUbpRL$uE2zfLraWP!j@a@vfT;Id(>kq<Tw<3cuB_CQ_pxUDbwYV9?{nRb;mfZPMZ$AA1?BB8eHJkGa8(j?GsV6<8kdR@N3JaZjuJHDsKBzuOfEs(*RX-U%H~h%f@f7-v)h@l$Jso@P-H1ziIBpNRD0{eA8eYY+ohCUqF;K`4%V7{+cwm+m%GBf66k&`|3ndk9=okaKFTW|0|cZ(*K&5my|?(3<i!%QvTnMzr^?YvDgBiyN6Rki;qZP#qew>P$AU+aB`*BM$OFu9!m0-3p#>m*=;`t%c^xQe9Pe*dPnr=0_+DR!YRBDzn*>%9B5v>|Sw}a?!>Yhd^7=AvJfj<~?kAi#cHF!x?p;G0Mp)lzJa)pt<LD}REqIkYB$23<TfB}8K*l#WLV1-uY>WWV*3h{Q{pom)!RW4G5mUqcjzH<HyJUxU%MRTvTVI-}xMS*!g*1;9vu4Ds6*24RF2Ri!!SKZHJE4oh!`>};AV`|AQMyYQrjnwV@_f8Y5S^@6f2}zwwfhry$#WXwF8PbUe3#6;N<1R9RTh&DX4G+wFzEm&@1~Dd+#%IkYtB--9)1mBG-V(0HxC!2hd)b=e5B~gINFPmOn2QBC9a9M8m1OAG6(ET&Z0s!KXM5?M3~ft`0@_i@d=QCTY<bb(b_B{AK0*gc1cjNq!klyh@P$#L8l+1eOaG9b`3U{FK1!m@$HYV`~RO__s_BXlb`f##OX4n%OlF3N;5T(^F&6ZYG=JVmQ>i7G1IKZ)$I^0>nbRD2p<Yt&|9>qI+oA4poU*lv<X7NXX;)H97N(7;=v1i?M_88kOq{I8{La#_ey@>@P%x#skRAGf=tx#&1?4810X>?xSGrSTg(%AL{DaI=lX~~n<N<k*UC7=t)bl$gA*Uo+SAQ3v3|$82D~n=MqhvVBkQbA>qz1)bIFOJU6Hzscx#l{jq~On-~b*z0!8Orx3PPyx$KS^@X-~BlE%woSPt&mp_8x%Le@&6IICTJX1fVwt3eW*(;)D<3`Qe56bRM1ZJ#!e-8|=Q$rz}n32@2Len~=r)sQrX9N8rX+Nrv=FOCm%71=Nb2dbE2uJ+}Kk2c%;iil94NU^ICQ+TH&p&-#d{FT$}@0HrkA`}2-y0VGA@?)=-wxX7LRiBhh2DjG*1D$S}3t-_ssdyXL#v_A51IG;X8_sXRA}GG%sIDx(#uY6i$}h9;lHS7P9I}0fu{S}-m}U@wxa^Y4om*0N_)_wb?ZcV6T*0Q`{Wslu1n|cQX_*}Kxc_E}`)`CBGmsVA%_t?<POP<vzj+;t8h%1*rR?nJMjVeI5Q>^5Mg-juz!@t6L|WW`BlH{y2kucft`I}e{r7xP+fBb?p6RjL2d&+U8zQ)>VtKu+E?^lbD1_E5n*dR_YZZ%YsuS-&IG&dH{-QVXXFoa_1FJA<!WQfhQ`0V0JS>12#_@gGe3HY<e%Vm<%J!5!&=k$Q4!wGiE!=c@DZT=xfcRU*4$S;oSO62M`XFs+`SM(cRjul3Tfb`E$rh%h4}bl}EU%u>MJFQTx!5_?=WaXRTp`9TzxF2tE8;$Fosj+!{IpT560qW77pM@b+3IvqjT5JUT#}Pww9gaR!n*OX3^&E`U&%;W(UB!Wg~}75W;A_#r;V+_elFti+fO2Ja=0>>bb{(vjcp|J3=K+wt1ucUBZ*}eFAC#nxKnKt1CQ+u=~BWaAKtkE*T<BNCd$xXS)8l_WX6X-5<`Z`WbtHDU@%~Q$!mwHHrW=%OgUr@Q=M7dqStisw8hfckeIBMXt7~s#AakqW1ZLE7^FH*ICX#Svm9c$6E$tw5xNIY+Ym|Vqnk8U22;oFDgUXE_WD;W&YvwWv7-}G2Ct_gV(a*3*6KLkvmUG`bFT#iibV<l@N5IHaI_bfXs{?Y<=i`ce_**>=E#`w=8zv1Pq&*_&nzs;oE>vgDj?Q$qfu}6M$y2z?)K<@7ORC${tE1Y6<r9jERs09&2A)tI)qi1=JT;dvBJJZ=*FwyJKHvLOA9&TFrgc^G^`tOMCh+2x@0w)biaAxISU}Jv8Rp0U0=N$BxRa>Bj$tP8_lE^G#eBWI?+h(H4BLkj!S|s=}o#K$CF{|F)f!`K@?>{re3XJL7(^CW5~Kf&YVh932RoBL$uxNx2Rt0-)_Vn$#Xnn)3|>g!&a7_uOom%2}@{VDsYr=-u{fw+fzk+aYIjj&+!sct*yAhr0oCq{#2&_<x4XL`HIrJv63WekqPO=l3>5`m(Kj9&A;@%|I(j6UKKkC&mgG@d+>Ex15faKfAsoNK5`;w*};S3k{)MYSM&X)l8N)mJ-*IVO1_xZzw~N<;ZuJrZlu7J1GhX4yI3Ln^r!s-=etVWeW)iiQvi7c0&CIZatc#}JKt%z(&gc&M@o}m8q4k=V1BcXL%qe#kLF~{>W-uc@T1D|4VTqzFEiyrSKJ4JJOMvdZSLLco6=Er8wM9Ps=pq|1vwMj%^#oy_z_p|0+H2{s(K=dBSx1{sa)QVtWsDWkzCVPn*NP|voQ%E$gL#at@#IV&{Y%h(41ft6Ytj2Ah6+5mZI`-r36F~2gRWWfyx8Dnq&1!qFzxoPu)c$qCD=ynMx}B7H~1K(1p^93S9`VN|fUUG79yJ07};Yyn6iJU{kTuHJH#TUhvI01Qo?236F`5=Z#c6wqH5ClE)=sBg@MjZC7b~Qni*a5z0qf(^7IZba1vSsw|IyN;+2I7E1*vf}QI1vJNh}JjvjhiLh>lVAIp*Mro|Z$8f8WD3p~XA%U+1sCu6AzBj6ljT=sWOD)QzeR2@prN_64Cc>t!8ZYdo=JvXzUazGF_IkSA_%BUX3Xek@S!S1R4fD`!VJ^acX4H(6EoJ1|M?=vGNs$rmV@xQHHFmjV_72A_qHRe#wE389c5V$J&w->WrR8X-FrTEhA+es-XmtMG!trU1KGY&q8cWppgEOTOIQa##19`My9&6@OgUPjt<XG{=lGM3TaMb+bU;7r14y7s|9hQWh0W);{$^>$4>S?!-kfRg#uEwVBYCnk$kq=c<JHClcS=FrvsyDQ{-y03>_{6bY%MCL=B3%{`Q$!7;$6e@R2bd?GKJzEi4{MZQ6I=$|7Zam|l}o%|Y?ewI5>%HdrALrI9v4vMxP+$>4RZyqVgeL`|LWP+1bT19heejO08PaT^gTS%9Ly7mjfcN<Iu@o0+yy~RTy$^=Yr*O7HX``Hky*tWUnOO>ErgyW#n|VU760=rUsg(F_m`zKP0H6Le_+=6by;@gDy97O{pk(LJ9MX3W!N`YVa?3_;Akqj5Z&IRV&6bBmPmMb43{@?^B#XI>K)m%H{as#m$$_7J2k}TEAJ7a$yK<~uLYiopbChZPSyD2HO(1i4geM_x(u{8Uba78wnu*R>3)+}LcdkB-xj4fTU}$N{clgB-&9;(=KWE?s@_ZrfRg93PAgmiMXFSxekaWm&N-1a%xvBxuCl;cNw`A{X6&Ic@;2n2;8QZjX5bM60NuitnJPTOO^?*9I$tr?Exbweu(+fW5Fp8S2V9=L1=^LK%rm!t#k<#$$N<MVDblzxz7rg+b}ps!M0Lp_+XLvvQLr6s@ndHk`Q>0VxIB95dO|0L4|r~x{Gk?K_G0fTQ7ncAL$@1)${DDZpQ#4>pQON*=-|sOt<kCRi5k}@fTSk7i3{go?E_#n+5d)__TaBAc2upYyeM#OH>NV_0cs-LG?pys(1(If3B9FJsTo{Xdi)*h9*YEGfF_&b>|g<K*RAj-5M#+r#5RBP+@+f;t_}c3FvGaqIc-CtEEdxkb=<&(cTKK#!ggnjC$qXj3HWO2Z{RT1G%~I=I~JDXRr3NZjp8=3^3^^(90IW*n$Z8|ryCl#dCQBvIY_*%CP#TRam}9{{)xBM)NlOPKXTY^R7U_I++xYsYa2~nIp^l>V~WCPme(2_KUpN2I{q|*Z6kiRzr6w_$tVqftWSH6-ve$noa-4bKeTRXVcCgK_pg3do0#9snhlBL@Nqcm#6=r)sRtV74qcT>%-)M#^@0;N!@uZA{8g*xJmXV5IqQiNtfLy~I)$7p9L=t2vjjS(aYi)cSWfNNfR3=Rcw4=V-7Wb`qF*ED&%J9^)Z_<_faI{ambO4DK6FoS=rAgoffF;LK4P|RoJCEm0V{S8QL%01jWOFz1IZPI*fCKgEt|G&jhB79DJVRG*gmX6JMBxcW>Dd&P1z$7O}D<MiJaKObVeR=8=>^Yrv`Iwgy#lDYPLtj+oE%5VBXjYqWEMOejk)};Cd{y{kBvpz+}RP7LpfiZVyo-BmI@sivxXyja!O4lo+at7+;eZ4@$YLKc)jYh6G$99i-U-KjaB&-AwmPHgEBZm15xQV#^M+7>-)eJ}wqv6SW=`8Ya*9K=R_4$&okF9PF{4G%kt3%+x4cuC^(@L$x|~j7|)UJ6#RgTq1cK#gf&8M2ZEUnaU6=d7@ZyVgZgaC)IG*;Wvo^7j-3}EF-_gVwH(5{2PA3w)?eI)wXJnCZ(9?&mB^so4G<iX8m!=J{_9W+p4;i)T`5MV{t5&fv<-pXy2Z>i7A-^Dm~TMQ?kF^d@gndBlzQ5m%jukhyq^CHuq*mDA7A6|4m(dc%XW;8{ZHREZvH-Tnaidf(Zr`#Z08V${3KYDUS-Fx0CwDqCFO;Q{Z)POQ?+95?$3ia#00PZ4P>zp~{}R*ke&a%eu*5GAnx@(=4`F=zUddWlItQ!WK0|Mj}07DpOM%_85dxe6fEa8t&xh7~<{p<X=mL{_lF!;6;(8cFe#;7iUT_s)qXQKt4fHD-5fsoCNh|Y{&uI2jVv{2B(Y{w07Aj0_$a2oMp)0eJ5qUMxH4duVE)t?d~0R^MrCpA@&;J@g^(9c*Pj7Lo#u~4);><e*`LE&Kd$kleRPr6Wwho$~TaKUZdwd!R=*8*%n_wD}!0lEM{PGiMP(K)7z2+0fMGxv^yBA7klaW+iuGpbb&acSm-&i=TU7{wTi{D(C?u*)<kQ7877o;*dU>h58_=Y=RPYoi-;+~yQh53wJYoi0NvQpSm7h?L3I?paVet#rBRvV5K;!xZQ?VwFzYxPcsz}h=(a{a8S`$}Z!O@F`#baOY4hx+PSFiAA$yzSt4XDiA=C`0p&20m@0cWF+b|C7*fql=$7f?Vf)!Sf&nW{^l@GDYM#6sy!HO7?bO$d^<a<y1zHTqpnTei6N{zC^Euk`XTd9Q?TuEN>o4r&&zC)+w+L`OKpj0D$SyKo(MKi38Z6h-NG+HTNDS_LdbE#Mpdo(;cNbgyV4pz<<sQrCIq-!mE2xvLnouMot*>>pUNJ_3-UWgKTEpC`doleYYpj|;-0w{buU=0jsm|!FBO*_-fkePuL#0{l_;cH9kMI{bOvqlE8g%V6*-KEAG(MnGay6#c8oSP~4pU(XSC`g5YlL`YnWnB>c#rSC^j81o*5qFtuaJkZyG(pR}IC$0s0RYN(CyT&F=1Floo+WJ$n6|#&YSKRuE()qMI+1jJIWC46!dp*EZbW`5<y>2|FQd2VDJrt(wqGXIHg2Xi-I&v2OI;Qz)Wl{?O7jG&UyBX8j7p?vm$fo!14nC>VHGMl*kSOuoYYBG`#7sXqC5B|nZ#S;Q4m-xDNYGde2HSMm<&Q^Ngcs+-6y0BNQ-1qNjxfzYUVRD6`nFSbDFj7c_O(vZ!S-YDxg+T4V3)i<=HH8P)vqU?MRl{?|}d;oeF_mkk$NK&T8)K8NHjvzc$k?YWNdcxL&uSIE#<S8#csxoIE%{crZ!~p^v~LXGg%z6~$6k1M`GS%QLv3TK*##DTv#HuREa;RZmC|ay0fN#ELTyJyE#h*Uwo*x7r0!HkOaS$P9TdzAFGl<+M7#>4v>xL_!*%2o6kKRh69nGA$KTnjU^j;$!uY9RZY;6C)_&R8`+CfLqeOS@xjZj#5<n&-%Z)r^%>Mt@e%f8{3=EuhMuMeSAqrTDpl>I*%fXUBZUZ$Y-(3!gz&m3?sqh#Gc9Bicm3Aw`NsqKrG7P_82O0DzG@QM_xoYAWgp9WyEYykgI)Su72><tXxvt8V&5u6u^*(L&X(fxd|u6KbsZ+H~>ZpB6lL~INj>62b$%VT(A<xCY$cCI|hmz#VrGv)`$+&!b9Nz@F+=|(A6wqi6yJ0DSF!kbT=Kfuqt7xH_Om?dX}JQA!F3wC*Y$T{^ChGu#Ow7xN$?To2wl^r>5bEaB49JydK+=H`H$M+bE^+tf*9f17bX$J4&wZB{Zc#2Ir>gk>$=PU&jdQ2(`bi^@=T^PXCD-N~yRrtF@}DHNmwCj5tbZUgRYhG%~l0i?yY=g!{4G2(~oWk#R1Tx@xy!ZOa<*GC>U0OF4hgS$8{H@?HZNrOCkhgfA`-uyUrr+hUw4DY@F5fM6aa!DNVDcAMI(sk5v%js!}@9LAHpN3X4E2Zh5^c#VbXv^y<JQf;mk-Nad)>rOm0Qn=w=G(5lN90g-(HnS(}XSJNUys=!k;do=f5SGhYayfJ990gFWSlZiq(Q0Ev6-hr*)Ry(Q%v2?dY*Fq!!()0pH(qvJa?al3aie@C{1$U~3QJAwhrv0$jRLS_t&CNVG5*^?-^C=~s=4fV@#9~<{pJ{Fc95z7Qb3z)fpSHhTb$;FZYse5EB?haaUSmgUmQdmaG9R~Y%XYO7s4v67PoPek*<kr5?|&<2FxEowZ?lN^Yuk)XALLjeT~LA$ih39)*U&;Jxu=X<==YXc4(`|*PW3DZa@}@{6Xi59RjqY1x7hRo7qIL_h=zV6^RNi424d?a2}X~@iOBn>1HgU1edbu?T)tW2472%urb_|&{Gp)hJG^B?2$Il)#)$+SJaDHDR?{$>mj^+*^R7q>&1k#T8W2+Nra%=0N)U#jg~^QGPay-pL*`t?@Tq$H3w$e4kGyPn2FqIGF0(WMyP1*=;2EN^~hcB$^ENjL95X09kiaV_AddyPrHli-VcmIE3iL~I&1p5$5xPM^HD?LodC%c+yme-7u{f#hI%?zM3X&dk2xN&VFaE{8eTBpYf=BqW{p90sAk-o{Mo_y!ur&tys?b1gDfPqV+UoMTC{q2jSnJDN7!_6vV`)ut2=$7`AqRX^@yGObTnF|dt*IE=*uakMtBwAp~d~Cplh$8+N?Y;r_f|oLkgB+S|g~?sNs&S$hhet-(gzWwm4@-EH&zbD~hc3)Nlwm?mbX|vxWi(h84#aIoAy{Ub|pdb*b_HE1%6rVW0hm#mldf%PM=pC6@sh<fvM=vSK(@ukp>|)%q{z%PLWtTA~>Ce}7v|6Hc@|hM5ymJ8it9s(2a(DpBYe3ana!FPNY8eW`jOt9WX~bIMXF3%Mfm(sKA8;<f^Q!vLrKnJ?|ko=Z85S(#O{+ieNSYJY1<Pt{~10=rUzw<VY!nj@k)Aip|Rla%%sTRAOTIi7D2OOKvR6QyK?lqnvTIzZ^mo??GEk(-a(mGo4)=F|6@OHaRbtpjU0?Ap`Q%piFB-JMJHJ~<Z$*lf+5HQ!XH@79pIcEXIMLo9W!Pf85DYY?PJ0b7uW;%}Pu@<yFDvnhfLn>5hU^{s!^VG?}4T0M+U{<icKsNpm~c!aD-EY!wyn)DLth1j*cC7`<zVLq)@%LaIjhCnPSN^eG|2u)-`ZaV|YJhFxuZcR5~0Fc<)M)g58gKCLf@A+wj?X+aWv_BWjGuPEvpIzx?sd2Wa!wrK*EoAT>{Wckq(ofuqcv{{OBP3eM6MRyQ8lZ*z2%~l-|Bd6OFpE{8(6T8`gcEIAUl0Bd|Jon?;s5gc&x8NBKl)rxx|k1uxHZ%D(B;W@*y#F}c5J-ohnEYcFBky>;Yem7@;!N^00`yD`^<K?i0w$xX4+J;t|CSCq?W2xZz<C!AfV$OO_u17#?l!rij#A=W1EiWb#XTSoljp3vT|~+Ru(Rc)k;+}PL4K<B`a~=H%uJX69g`sG$D?)VAeu>d(n6urPqw{Kl^;~hrVLOW_|G`p8;q&1g~Q}%})(nGJ`fUViqk>huAG3@uY%cjL1R5Odu(W9yX{JMNM<bJ{;%QT#i7ntem|p>{)(I>3_7isatfgxRWvYW2U`WW<=sBpyO=DQcP;Aurt=80!M)-k}dFAOgPDFJW=Pe)IrmTqR1<Q+oHc1cQKBFX#Lls4M6`34NSYu8uS3E0l?n?xicrvYyzRX#;kaIZ^H|OJ097n?7u*lIo2C_TMk)-FE5XQkyIIwEPJtiJnD7!7ut=ll>_T)XAyNB-e7SvmEQ?xqQ(}|Zc@l*uhGrJaJos~wj^4xgpMftXPgxwrxRXfMDGx@B-u?NoiFK{R8p@xmz*)-Gs_7HLs%{;ad_f`N@JZW1~opNELPAp;Fkg!NcQ`HTxo9Au@R{RR`N6d?x!mQ&!oyiY(y3J{!aMoXEg4lO^?rldu-C+xkQ~)bxK!od~r%y>(4Y6T6YGr1}y~sGu~i07K@Fv799vFm{B93!~x(9^*jaMP`GJ|8%fttfhZC<S$e(T)nsJ}Z&Te8w@u}UqFOa|kR6BtDIxc#kzI@KXAPP9Vdyj+!COEuN5Jh_xMNCnL!XS3ULfFTKj%<He=3cKkKtapXm4J$Tw<`w8)2F;kB;lQj-I@UdC>~e2S)M;YLf2UG)M)efpoh?;=+z+%o!o-UWP5eJO&v>!z70Z6s9;&Gx`|##U$HJT5h?EC^70MMPh6n9JJZ)TgW=VaTq!gW>u<Ik2dgPk`2D@r5wwfi`r-0wV=}IL(6^&bHCw)mq{VUoBG@14huV2DXGS!``)Osk^44Dq1U*nr0LWHWUuxx?V?p7{gsaiz;XJ|rT98GY9FKp#MNLtL9GF#1x*sJGv-hWsff~o?!<xzy97X{a=L@*LvO)A;*EmF@9~`~uZyDz$e`H47fcF<r7Iq0I2ipnzo<?s2-{4Q-eQ4|HruhxH+S_QP9euvjLhidu`f+^mKKv4_UtCXU{!%-rb31RP_rBU!Hzc>fIz2_ebchHT`eRA0yQNw@GS}F1+Y(9iT24ko!o@#mnDM*`!1R#*8oj+#*JZYBioR8X3f?pj2keAWLpdErJCp>4o4Y;h$=%s2nXH2>RtI<-Cxqu?;agEb8pKZe<JyBuvYO>bvX`9F8Pts+0Ug2@&8`FuUfwnzQ6uL5>qCLDP9tr#$V{=4|gQS0&mObrST5_{ZDv6<P4k>4{G>yKMls@X2rq5=GhE87^M#g&y3XDUj!+lO8i>H&I!O5Z`<RV086#75bJVDgwy_R$&uHFJlYMyA0OtkA6Rp&0N$(_mTVvzDyi<8;w`rBBVKbJx?>Xe;4l=gx8n8s7ATV65U-o#b@>vnjkH%w@HfWm^@DhAj60$T<MqvWJ%cGnCY<uX?jQ}22ZJ;~Q{;xi6H^fs^tT&dkf!FS!<a@58=I}=pvTBevMc#PH^xT1X>dskx{uI(xir`X!Cz8nw1yy85JTY}_Zo{@jHvn9kw%M6SUe{oh(_@D?jVg4T0wd_NCTiCHw=JiZZvUb%GxPN(|%_LmW7oJ04$S(iC+rRJ%e;h(HYC}HyOXKC>%(xsm6%O#T=an^5cdkyEyd!!N>N6?vGim`_sNIe|WplBPExtlje6z-Kv;7d8v!=Kl~(}@oT?J|NcM9F8J##d{Hx5-^|OnYNj4(+fCu8Tadq6w8^$*-Fr~%nkhcbz!riiqgcSWsL3Cp1hyC*SxE}PAD&&-WjZw_B9|2f3B;k8{;=<YaCXN!0TjM%rXNdAZKdAYwmK|YioBpHenSk^wTo9TzLmj6uGM5rhG7`Jkn%uh48qEW4TVW5-DbnSE!AE*=gU$ET6`cnqLACLqqrr2h1KLRlw4T>C)2k1<s{1Tbi!*!l$zQl|MACtKiIY-1hB4*s`Yo-_v{ukVN=w(P6VlsyT$j{JNi#PB>=zryQ-{$%llHV`k#K%ky)a;A>NH@K>=bGwd}c^xjbI>n#+;Pd@&TXT(Ucrcuc~L<fCRYA7I#LJqAN?XpdnL3Elu<QWF3~3-zI_@<tQ}!vnwQ>7JFEm;B_<^ru*<gYAD_;GPf6VI`EA(OS}5m?NF*<+f6cRCd{lwr({?`&_nMimCUZexSOXT9y4v7pKXP+Ok!23_9a$lDF4-Uus|cXP@@}kbee(61lmEL?YmvR1CN&(}KR<w&s}xhg02{Uqv@3QR-&={JAXa7r%<`ZBM?2P>RSAPn0$s{i2g5LI-ehEaaPAI;mdLQ^<s^A#~kX@X$FYdvOx0-@hEa{_{^s^zIJw8`T&Y6;MJdoO`qw`|M_0Isj8BjY1s}0zJqYCNJ?A>xaylr{wmyH5WwN<ysLqw|SylK1bxc6Jy5ao7jnaSXi<Epv>}vL#~0u{Mw|7r1wVB+nw|tC%wTOqaK`vGkNsfGW#y+W%)UyXdM>EBLVb;+T)#0dW+~4M8!Z?O5%vjdRNL2P0y6onnKpQziUkaxqQujS=w%}hn<-V&-ju_E5Q9k*ytiox*1|xXk$B}3&^_rShrvvPd8Bl5pzB%I_|z<0Mv@hbtL~%Ynf)fvb}ZV1j$+t$6L**n|W`|ymy3D6y4j?1upX56P<RdQE?#ov%Gg?-rIhd_s-0FN9MgF^WKqp@5;RQdK{ipbRK@?y)E<J8z6estL3eV9Zn=rsFgSGaL<3Do9!HkkXGF7#J-M%#**%Z%PJD?|Kel+fzEfu^BzKRu@nrj1c8CzK;qS#MFA-N!~Peh<^;iEtiHQdfHWHGA)Po0)~<0Ga5jzdu3e+Xny|3T0|>xJ=tKuw;OQO>$HAR5;vW4jPBWNHjbCh0^tWkfar_(5P~p7*B7nSVpP%K;fbJK&!Z>fseOgW82q~#C<XWnj;pNAs8S+tHC74(YWvShSM=+x~$AEzpvB?;}61GJxWxMN=Ux9rlPs-!;nAGXLvaghco;L`rD9$sG64<|5UegK(m4i+s1zj$I7Bj(PlCaM(w|bB#=}+-c^s!U_%ikW#&}yMgH2I4qunLM_<hvPOu#vXj8=^~97y#o@7pfE{lE5dcLMW1DIJ7Gqpk8Q(*aFneuIOvyFgBF=%~e0Any;(h$jB9K0)~&r+~X=#a`D=AS{yC9bY|D<M$uw@<BaHaX=?HM=S%#}GsPj`d0avHcm_tKfjohLb>V9tia7GLPZ-yq_7i*Uk6@Shn~#sz4L~oO-t$p}WX>~7ton%m`Z$@~faCM^p07<r_eWs*1i7917SHgK>BQ3kVvh9;Y^v<okBBHwd<f~P8YQO1|5b7~dq5PG&16rP0DqEajYw-%6^ZGbK<xf;KJdr+z|Zml4Xb`BA8-c-ke@I4z{z}||1ckzKg<XEujK>dhxx$xSw8SzeQrdMY)u)5Wxzr%e;7MQHV1$c)e?%lJl`0N9>YgDdjiNnJC>?s-YZMoHfx!ZFEz|4UldIN$(t7&Dg8G9JY*0rdRlU5SKUaMHoZg>o>WT`+;2)dYLqvO90RJ7w>VM`g78ZdU<&EW*iHb3?m)|K&1$y^OdRMBLM+NOVT3R$z@69@80jqy9EkQlT|<5t$9E4@1(#GJVZn}sjY~S1CU9fh4p_bZWv68f2mA5VP2lS@6R2J3c!3@EUw_OvF^Iangmw&ZaUaoP7_g$6up*)=R`D<gkDuW2=T~wk;YQp+1z`$|Cp$FyQ=3sF{@0}#DEg`4bu-d6PWrY3P0#MCRq0dGmAy=Jm7&kTIX611w+3*KcL4O&>uwf-7g_#B?v7th=sg|qQWBO&oDMle3qt*qM$kP9ZA^&8(XAQAveH2Ng4YS$K?obdbeh67JI9-Bg>Iv1xD8L*DWsY?)m5oh0C|DpzA7(8q_m;LS|c&T<q$FkmW083kfcHKU;y!N!=!ks8bGasEffq3o5X5PbW^B0BPipD#!9FBPOvAWUx{8c?TP6KR8sc6q=UJPRJJ9skd+Et?F1Dwx1JI$3@=pr<rV^ThAl6gt8N)+;g)CWUX5b=Fh~FrUXzkVL^D%y0f@U}KOX{+uWz_(F*ihXX2{oEpb_JEa>K8#dzFeK)K#G6aC3D+7qcw=9b1^oSQQ@6u)C!k10|r2vLtHVy&2pCxkKr&YX1rhDXE!2Q77&E;w2QXWrhyy&rI2a79>hVDxewIsKu~Rm;+l7AgGGNi&tQm3nM*k+~Q&l!$wvJ5UgU2uq-QpxJbopY-i2~Q4(=J2y_9zBp^ZN@@>srhf@WLhCpDGbP>!wI4Z-;^?D-1Noz~&Ph&c@LRDJIh5%8Ji-{K#8mC(^kt0)^b25(uYJC<9!Es~?e+4qffae)<3|k?KM9m_hB1?!35H`Ji&xycA2x^Po-VhY&M7I~`QxI#E)7|+Yb5xvgDI!oZ;hNe(fDN6nt$4-LF;a?w8iV)7-J`e%<f^DhM*0sb*%)8SvH`h|rZmL#x7bla#131VQ3ty_r{>Ku>6ktv`caf`p*uzIo8rWTB0R^c%&)YV!TG=WH1&a~5n&(CvdC;L{tS1T`o0RVO8K%hz~jID2(O$GltVx9b=<bH_ip2=0DGO-lhr0B&H9<$7v)&i(=U=3kYIq{ANJ+jQv3$Q4XS?PD<ni8Bo|VPt6TcCk790*I#FUE-CiCog^zpMdax;N)v+oeDeJ9MXpPA~Evym|TisVtUl2G{)&USoC-{_l*w#OyG&b5tRp_eCji99-*{WZb90L&LMqwr-KLn1WwXZDsgfQG9%H&4(kb_|~2ZcH+p)CUea3;xA<lsj6?>=RWPm8HYml!>tc&i{7=|N^W21(+U3UN(B#rECmL=-05Jre*a+u>bH+h@hc>O_C_<n38fjx!I)sI;-Z!yClL!-xFuQz+!C>EYH~aNZ%6s~U>KguV%J<2e@7ZPpLC@0bW3-<V{di9>KxFU<@9X#7m&TCS2A$QY+q>SQB`uohju;ZYuN8cCq}cCo7Wz@A8p&aK|$G)Ly)e?;noKmBYoI3vdr<YXCJ-N+*^QSMhEV77TL7)>+oA?+;5bE-xnaJ1FPCo*YD_rOgCD1b@AZ2S6Pm8dR?`E-jSV>J$lFr{Gi(smt9Y{{$LAQ)3lz7FHNnN|^;G0a;@NqKhDcFkel^>=nhf7^Bc!>6M)b+ix=c`H<%GBJgQ1*)5&1e7CJ25s#CB>(zedO|Il#jc+_MAhN{`1!2cbKzMQb#O{DfmlKLt*n!8r3b)az6GOM-@b_d=~Li)!YT{I_#>(&q&6IH?)Q~8!)jlaLZCzEjuk)3r|?etYoB03&jeeJimXr{VraODMMw*iSL@!+NbYgNqSV`x+G*k2-Q(Hm7As~a*N_xOH7NDYFB)?#jPs;NxT33`tW_eVmo#^{g&I8~j)haHNQEU&J;^>h@-NA4OeaT_Q50U?B}*qozJzuM6EuomRad~u>$+Vz+fH^KQoMA~({dU!fc-v%ZMXU+u<c`{K=}wRelYpa`02L3<-m*<;yauK$nYffeT7>fW8;kX3dK)agPeGKxYAdcaZ3%aSZTPXDQzWq<;3krX>$plA9qg4u|w~b+A!1kJ$tW&Ssja^b_&OjXe0@I4XEmM(@%lm*qCM<E4y&Xvi(@!1DSD^;?5g^raH5^Ey23O3DHeF@C^$L6l-iSgOqmyfv(k!)vyG}7+#%NJ=;;M5xu2pw~%Eak=5Q;JO1N}#C=60Gdodcec(6VFu7T=7;HV^4YmN6R(*^jP)U)XR8{-5sTav2weinat}|i?rB>tAwHSdvhAvZ~d5Q$uRopZY5{o;AF=t%@WN^j;(_EHMH~M4PL{dgwv3kDFZH+{pec=D8-x2c}gkJ*Sc6iiI1%gh*WazBx&a~?ouO_mWhg&uxl;FnVl41@m>S2Zb;anG`aifkA0XuHAQQVY}l5P!q8tP~aFg+ZoMkxuCncXp10aV%D-zXsDc6|-RWKU;XPy+gsRmSQqJaG5}EPU|KWdAxNU4`kSd}Q(4H2A32Nkkj6+L1yYmnZ#lpUZ+pj=8UpHslHxygRHzj&E9NHa&6{EhL-No)}W|Y3VuMuA!qH0}=5$X0$zFE5b{J$@sFNoGfXfqI0a%!EYGBL^>VQu1MT6Rf)mxe@qOJ)GrGYNm+Hdng9_-gHj-ENq8YCq{Nw*%pIjEYs_QV#BQNNIq43gR)pDjTnr(eBtIL-r|0V#Ds`%J))1Do=PS$BZ6|1me$3dlZ>tt7_F}Ly*jt72lF}JUW*W(WfHt$!<Mz*p6`OXKX{8iDut)SK5uiu%yk<gqNDDQ*sRf0SiuM&g7DCc?GaJ56&7bvc$*~{bXAfKCSklX6x#2`%K*({h7MbSi(f6)~J+j?J>?j0RnTW70KpPaf?}p@ZIVd`6d3Y6I!!CQo#Hn50)5vHAiTjNph1Sx@3EQLR3783ihAV_{M5}KrDZ3-!$Gr2|NN6Tu6XL;PK=oJ*G-VBpAX;G!%8)aq*jSG`oUmMo$$jbAozQO@-EwdvWdK<C!sA>{pvczv2!_3vaeqrvwY(7*oV~seY>WFE5ZREn9B}8yy02>LfPTmqL#t=HIYrs0Mv))8RUHfa9QS-EEre^jc<wFWJBY(nKrc?%1+}%VpT;ZAnwWm7xXAw3k3@tZ3_Uk9o5AB-D8abPTO%5r5OHS|8=?CLm_oOg6@j*Bs5R+Ub5x9QdJLKnT{~PgX-&2w9hS3P;?rX|3xolsKbplhaB^v?1Yoo>+v;U|6Ox!df*4Ei;h+b?Bp0v1V^y*<0-}wG=fkZN$cc%D)T62eYp{!O+k*{8y+G<^fNd&urX7MK1XfA!wneL_FEjc8!Wz``Vx=%G;42&48z4QjMRcg9D+nt7Yf6~5O6WV^>nYSp18K_O0Q%6q6C@0d@@_d>pob!URw)e<H{O@%U9vS(t?}BLb9tl_-2YHJx%N+DK5;|r3T?gPjDX)<4WMqfOjWl`73w~Q{bw`Y?9rt`h;j_#gicUvrE1vRKq7iVs{P%-N{**zG*I6`7wpg%s{%|C7bEv(#)Cp8X(()&t?;m?qQm~G-H9C1TScyDDk+|XAo`a}%&?H<tZKLX^-tN&6Lw03A3K(~&RenYEiWyK5=d>_nboUhVKtwq?jZ`X1I15|Ewwl-lu27w#mAI(S{ZGG{`J&^wyMZo8UtP3{57VoSNTR*Fj=<Af>idBuPG~K@u6;I{1FmBE6`ws0HIEkHd+jUQO!v>HfK79l9cFQEbDeaPzb*ab6Cv((B<VoZlp)~bhbc8UAd*Kv{2l}Hvt+#ic~SB0;#m_Jvj6=3)YE4P5A-NAF{DmW-f<w6PQhL$3Oq<ZK=&a%=yAn;IEK^U>)9LwOsm6%l%Rzb%e_%v*#|ML5aH{lrQfwr8LMwitAJP?x3a4)C`JSOi0kAnW+P)EqPM<wTF_IJU?8gsylRymevrmJ7XE?S;r?g>?uX{CuSin&BxGG5d&;T1Q6-F`1U0R4ZUocC7-~yg6qP1Na&H|Z0Wc4yok4}ujftv>>_TyetWEH^Yt56WSBu;Ya;5>J<f4>)9z567u}x8dXJpgf-L{r#}wuSm-4Z(SBq{7YnOp1YTFZ5ib`RYQ<xePL&z5G=%-P=>gI+DaLBM-I8qq(t}JLY186~Kixw#iai5OIH;sL8xM;`>)Z%*zvpv+8pF_*MrDk)^DyP`&lL;0sNG6EXbSeQXASw-UM&QiWQtPKhmxEzmOPGsvFVz%S(JbbkJ9Z`IAdq<gF)A>X=Jq2#(e-0ZxMXb}yAYpaK}yDVgB-Zkp6h^H4IB1EYNw#StO$e*OZy9>Adc?N%<w%NzUlX343lUFCFHj0pb+B>g}E7_c&nH9G_Z%tog?&+8dLxh@p8wAiV9lb=rgOO)SKGTHG9xK8_z4KjgpX?zAl(w;kwYMx<z<l3P;ofI<s0DTR>PpaWqV2Z|1MXACCm|z49t_x~`;kIcZgbB3>uX^#A@*vl9JuDadH@G~y5a2YfKE2%m)TdakfvP)=h<K)r-R5wuhcyC!Os1<SBj<dSx14~$Q(H-M=~3y55$Pyw4-=org}ba@Fy*5*i{C8Qsk1sAovcm?nH-7I9hTficI+SLH3UDLp>o#=tdjRu$`26+%xRD|AK&QNZ_HKQfi(OTl4^+>v7IlTlZUCS2#j1qz@(Q#a4$2#MkkxJU!JCQ2~h%o$i#<dm4NMABY6A}5-jhV%Ve_KAA0^95V_^4y@P&A0gem#&z%-$;@6OQA7eG=05w9@Hs`Pv&C6+iczLh63F3o#w79#HG@d%cPXko_Cq^3!M^0!FDpHomO@i|?vBY==zb3Gk_U4)+@)@#|T#kI}Z=L!NI#J=sT?t3`@ey?v^7&z85yGw2Dd!s}zWdZ?}~<LcbsZXE3!27V{+y5n5X+@kBhyKZQuoeL}B9b#ih15}omNbXS-+DTfLTN-UrT+|qvxZ|qDc_U!i%tw-=U9^vC8Kp|(w!J@Q#QYhNnRta7a3Ci4!^!=L<bG5K|L)|zJGpP{ZU&&zLjMPtwGl(S<z#TmFu`d6^*p*QZIrt=Gr$l6r`iGbaYkuKK`~73<lF;_vpO;}VhJ7X-k00US#vp~oFf2~OQCF&u~zJ$GD?C#*n=EiG8L)5w&!?T_MqQ$SymJSBdZ3Y{JGq&7KTbJ8&9LwpcEySvJa^dqga>3YH2t~b+sO>t=B12;r}|5UA=iZ5!A=ECu(~2>&}%LIw(zZycH+AW^r<|IO$oO?60n&Do#cgC+qv-WCx&7z7#(zPDWNFJzGN~m1j@Z9wQ45R~ghHPKCBEANmu*oAh=oEi01iiiDw>ts%4TYw8;lF2#zZXGPLn6>$`W_bXKq%#d7n-Dq^MqXHBcFCe^7aU&=M)l+D48ks=|9<Rvd?hURhrHT|>R8{gfK86^aE5>wuff@`Zkf8OiLxp9%JgQ5e$mjNE?#IhN#fLCVqv0JTek30{bCTdjDBGCbJ$y<MjqWZ0amJjq6QFIheGC;w{5DM5#bQCtLQO<me<U9ZzxAb&Bm!?WI7(XkE7}Iad)(}Xl9g9NfnO;kFVYrO5cAyLZKOg-Z(f!9>Y>G<K1fawj@dsv6Wneq`>E5GYK>0k$InKgcZdA|Mn)7SZ-P+m5`TQ0J9*eNYa*<RmvTkNGAD8)$8RI2Ze!+B80}##X=0uQIr^KQl#RCC&_2KC=f6KU+1rQXm90;7`~~25{jJ~acbzZG_+78PE@9fE#qi=u(s<&vc<pfAF+=&=(w{#)Kk~fzPp``z*TC!2S7!IDSna*8ZRsUx@mQ$InD3jejG>?H_gl!#eG~fR`5CHMe3MET^R=fRNrka*?SA*go%f|iQ(N}Sucv%sc1rx&b7AtndU~1FLKaoJE{_Yx)Xf{hO;^rv4@TfA%JFRe_NT5&!fTgd55QU9^Sf+sx<1PNFGD$#bx5;QC}(=N{GDIeEx-7?^zZ*}stmoZk1xW#RV2n5ml20BEsc9e8ayo*vAT?aYAv>j)@6hgLmkuN%c$mMRI-x22?smb@I&FRvZ*-!0#2KiWL!ob`RE2pW69!K<8Qf)M$J`B%||n{r^lg`RFb<8%k~({%nPngtajM%G38r+^l1EiS*~36a6Dk(;Zj(c6R`~lnvgs)c$r!MwH}8|IPt~r`+oI(`x=%@hUJxExrW{aX1EcSdpI9)q|7-K2F*9KD23(fune4n#6@pp^&D&{Eca;612-p;abTgEq0*H8rBC(U3F2;nh2z{4!z5XSAuzNY`?sDBW77x#V*i1+qNX<#K1i7C_IjcP8Qrt6^9d)IegIIdP<l=jLJOxte&TgJuUL4R#4-}yFhZJviO7ZmeIwoM#`gd#Lna~{uS;k%vVu!PsvS@MfH;GX`7G%&RQ;#U{<=Q<z)kb)<DGUXYy0d2Zp{<6me2m0KKpC<?1K#~39{<5PZKtN_19;A65!Cjr_CGAPXWqiL?IQrC>Tw^5Ob0dk4Z*JpmUI!Uwt$F!Ec)PeM!@LrfK`v(zN=+G_C(ynznu|O>3E^rAw|FYu~47^M`3#{aw<uKfW1%xnS8pELc_+EF%k+_B#|T_lE_`&Vpt9-!52o7A*Tm1q)8e-}{XDv)3Lh3Y+9TZa{^E`D>CtG3IX=^9LpHZuy@ob)ywy&}!&0yVB~w)^M=9N(aJfxEpI4BbGOmsBL!aq(qf7%y{jBw7RET)6=cu=~g#DXBnV#!c}L7stNlG+m6%dG!dY)5}<P<P-*yla-?<a6~nS^C)f=zb%NbmI&yS}1JY)T?cYKT{00(!##oJDx8sjW?<mW02H0&T*v*C_0=umQyWODR^=+VojOB`RFkF(l8H+tM0drOJ1!-RQOh0frd6@z3aeY?V-%<0$4VB)q&BE3+aXHg{7$UNcrRp)Tlk3tuTBlkymh)m8Q3>HjTz3i&j3hqtelMO4w*UtNberaRYQ&tL2)C68xAPsst;K_AdOWEF5RVea_V51+RCoUlP+i0O`A!JcZTCk|UCT3W(<nbeb=R*zb=OCz?ln}meu3&5MtfZMtDhF;rG)C5VV#)AnO%h})`p{F6revv;TJ!|lKZJ(i=$(4bTr6TS<lz#m@$!akrNRKE2;$SfY@PGzmJnQ%Vd-6wM_OoN5?7SO(MF!w-))S=;_B)_R_y+s`sx<_2F+tO9aQ2{#`^zkCw4-nE}7^JzT$E;)2=VB`$d7aQ_+?OeZY*OJCD%6daGcd0ATXQf#)27E1^8e?`O{pKX$FZ|m$wEawduyuSwnCj$5l_FHlqe6wjs`=S*!^~kb+2+&~IFS9|mxA_e-1<WrSFUI?3TiRD(;Dpw&oi;6AAu#YrF!1^z7&y5aZ|Y6Gd<O;wA?3G%fk%RY&27Rj4lwZk0T_504BQh8yuX5hdHvDSy!;v%xFr}^-1~p<xeoXOVk2>@I}I?1ZI&N{*chjN1;jQJ#P<K%oNETLkIR{VJKx5cEti%H;fzU3=cyw-Qzg>K&TTh_|6kg0Yv*ul{BXDxKM=jr`L^O@lwPlPLy|6d5Ig7>WJ!YVBiu~es-D@d$XHdg{XYxC{4w+|<$uTsED6gb^zY<!t>tuW<aBK%^lvBhFQMCa|JrnI=XCA-V7e9wUi(c6-ua#Je(iU_`wip$OzFBt`8n5khg<g_;Qgxce)s<(-tQkKHt1^~_q|pxuEuNsc@E+xyJX;vjAyN0y>f+aDv=xxPeA1UCDiJs1dfE=YsSY~y=SdHosLw;tT*8PNV|=9#*)hRVqF|;yJe>=en?`in7Z^FIbye-Ysxe8AY>-RrOQ-W+Qa$;nhN4l!Na5(#i2B(+I9p1P{_tMzpDsuaQL(wStrt6>{tl$y?Wf)YF)9>^xKwk&_qmXnmZCl>H3w}wQ3Y$hyuCYgl)~8M$S3Mk;Lxy_!L^UY=kwtU;=uj<y+_FdbWx5U(Ky;Uj*hm)f$!p0#B<E0fMF*2_^h3Rv|miU)#K2rzU^+X$}P6Er~^vbBW+n`**~K8pH-_y2D6(g*z!_1);pvQ(`2<<>Z&uq5yd&RYm?GSJ%@K!FKC-1jwg;jT<#QQjGdR7G^6ze%~|b<>-%8`5c|lwu9#i6*UMHZa0xcBixZF15B1}O+KyQuomwTbGAfv%_s9zbga~FaK|wyI)>uCL0!4JL3DXO+X>*7ZeEzs7PHBEZ2fCgFmWhaI-tph9`8{`=F1FPsu0c?nMt2CWeN$UC3_nT6k<=7@xLr(Igy1TL^ZdEr8mYZRQsdG;u}v|0c`}48eh6F$dDZx%@j1rJKgY3z*8rs5p5@`UELksZRq#0&$~SYxY6ZW7Ta21`(4x_UD5fP?kJ<hDc$q97nZyH+rV97e7Dsbj@27Xm}CA(INDt)*>D3K8mRD<sPMew&=cjwMvb`}kBpsC){s9Vwn06V0w3KM{A3?%#q%egjU&@*Oon~{O1~wq(PDYUAw#_^1+#0<%T<SRXMxzW@9!~H+x7y)giT9|bS#r7q|A{OB&M<iLo|!NGCp>r&A(87XPjU@+?rsj%FJ&VL49obO@$I_1#c^N${`+-Y%BfUIfuV)BqGW)-2+&->mppye?(Q()nUWj%0@_nZlhPJD1-#}#tp${CYV#bdTaFRht&!ByiP9B*NpP7*xGkY<JNEhmjz%Yw+X?{VgIBiP~-?%1o{NO_9Q~iKl%v%F7sPh*~D$SrJK5RKZig!g;zU~_R#6xf$QY`kAnQ`{ZFxjVP#9!7w;>kcPDc`s2oje!M-g8W%zEXf&X{Qx_r|~`VC9&UWnQbL-q+aV?Uv7D@QXmAZK#B%OGiK#~(Hv)OQMw9kK|nj#K+%1qTEo7cwcI#sGuF|3?0H%^PE{;z?_+6P#qN#CDA>9LY@AFlZ`w2~tDYWJI(N1wQSVKl;?Tc<T!?c=R--6OyVsD51ryCt*EXVGXzW+5%aasfjTbu`kaz%53<WRa(4y_77E)T7>&f;izKTqVR{wG@V%w!J<vKqXjzH4eEx<wKv|K`U&;Rvexq>vR(U5>LzS%NU_VlLpRy3nQT|x|1Kum5xZL~M>sr1-X0>GB}xo&EkT(qU_Hc&GXKxRkxsxdkUVWX%U31DYXd4KPGHWq2v~1+>)j#9Ru?K2x}+uO8E0$7dNkWq$3nBW*B2fdC{t=GHO%z7bh$W#Lk4P$ISWII{vy(EF^4d4xZSF_5+3=-pVIL@Ik0~2Mtn`)_aj^5=;QJJz>{l+mA7V^N+e??R8SfL^2N@5+p$(Eddqr|97M1^imIJ2h76b|2l66fq+7#@hJT7^-8f(5oV*2@lzRHFRw_y4o{rSqE86n&{mc6&pUgrYVZI_`4&xn!MJ3)Ld)fUB`cPx*^_k>RI+_%VEVF}jEWs}7KGM5tq7_l6v{GT-yCrqld5(VS8FU<fT9#W31H8U^3%|m*_%l}f(qwGatw&N`FokaFH@aVhVK|>Y=UsAB?UC&RbW%laJRWJYRyyJ9pqdaH;n>ZVZ)czK_LTnVXXIf~pxBm4pIsWCMm01hSs9|2j{^Q-XfOCw0MHb`L+cv84gUYxM-{#vNYlqdUaNWoVp;=!`e^QPb(`R(uT4(4>7H5u$4Zs@Z#;MN`C-aO2uV7(7VG&N{VOgW>}F9Z!NsXUq=Htsso|}~jK$UBQOT%&+p!AR>mwN+tEFF9%`B>Y3gG&H35Y|j4|j;g?RXXIA-{UUOO$fJkFeNQ`aHwXa75dzM}Riyw}yt65h%cN`BCSV0{Vp29i_TB>cnOzQUxkctORDaz6*70EdfTIdQ2hY9=}aj<@8k-)r`oB!4w5JQJOc=TXtSa$xnNQ)D~KlBidb3TU;cPJhP4)a>vXBAl1N(<ax$?2ha28`2DfQA&KmjKs~iNHt|2tP5e3~UrrUTyz;KF#SZBz@2f8mL@$ZnB8!)EK$_OaQfH|AVjGF<6)u@XpwN)YRS5-uw2^defx3NNM^NyLjsqsvD9%9Hm@WPpgtI3&)gZ{ND8;awq4(Bev@mo`m>4mRg=#$?Gd5BU>6*5K3oZ$ylCnpk;DSu523d@Cz%bU5^lK`Lc<8eN)k0aCqCSFbvTG=f!XRi7ve9pV=#ho2;p%jy2-lMSG)Sw44^!|SeZ-|rkvjRsI{9c|QYRn1S8`oD<xVY7y|#rsXm&QBTQ<Y7Q4VL2%OTy9Mlhk(NBs5hP-P`5oBc6V!`EV23aXefs?9MhC$$Y#<6w}JEc8zKVniG?4-r`nXAT9K7+Mo>Fh8BrPo3QM)on-}FR1Eo>u%hDZoQUPQP2{-Y2{lh#rUsZ0ZI9>)M!ZbmvH`WEv;Ufy<kvDO1K{>(nz#J4UcK{^LZS$J)C8c3R)uP8pmT6`cSa>!6%f<kxTwFEEy^H3Bd#|xr5Owpl0E*KsH(}p&`^GUFCo)#S&#;jZ850=#(nf%q5#80y%YW&WLrv&SuZ)WkVETws{rra8AL+FQQqC|9UM^*eU4K>`l%34rM&&UCmnUkfBnk$3pX1t*}|nmeV@mKseXOF0I$YGd4|e24!owEzpjG(2o0ZUClT@9iKJa+4a+%y}DeP{nhlZ%b7zmf?SWc<47&&{dHND^qlvl!bkgD_K><URa=jg!M7wNQq>+<glbz6%3*G+HlgsqyS!<Eju9ybr`2MRICWht_2+``re<_WjKk2d#&PeeQS#CPtm>M>FX6jp?grTU8aj0=H4r<^pT+%O--cP$m)1xn5Z-mb7w~%G^YLJQ>g`<LD45Q%&9n3N!H|s0Y5SE%zqM2zI&QLlxsz&~y19d}E;|xBhzN&v?Q@6z8|l<F+Rg+qQPD6O-~5O)y70Ce;gJV7Fa$$X{Wx2<M3kwt1>4aAT*FPAb)Cv7=mEdSjyC)`B~m*b^tOFJ`?X=&V2JH@=3BN?T8#AwdYRnJVjZwy8^oYdV$4f8Apj1`iIDi#m>JI~WCb+9oQ?Aah$a&uPv1~xExShi9Eskg!50xS{SD)4MlaR6*iF8^)ajvgJrHX8cI=5qN!4Wqb~>`6OeL9&eZl4?Bqi=SCMq6p*6Yk&ZW_29nWLkXw%tmXvN{5Qm%3Q`$Go&T!Q_&)Zaq2l9O3?n6qSk!cwRM;baFkr!hzD)j>=!5R61t#e2|oe<U|eH*3~fy@NKvBFS6CE&bA$_D==M_`euHPUBau&KwcI&*UF8YS)_pgqH-M>Ub_JeYB_MiyWDQ(%(-Wed8TmRwx}MfCI0PAWy{ik7%Oim?R2)WZw5#!NQGX-a)%TFQVi`IACo(h`xF^Rb<)^c21p8=B$6LFq3nW}-5zk$a$JsPp+f9fS!|xrgkWRhjc!rgMAj0-9Z|!!!H5_O7AK9G>0gt42oR{o-6&oF*kM@@n;50F(XtXdLx;q8j0dIorI^$yP&;=5QKz$D+`&vs;1@-J6eCWtfH%3wNOBcWS_YKifP$-?0i|b1!t9X&1(~fppl$|~?tp^Kc3YGn0!nk-v@=OJNC!b?1eTG$$oN=W4H><?WxFv%34B-ZbH=Lx8OJ#^2+G6c@s%<Q5l=?Olb-RUWf659Pw*Sm*{o5rQCnRgTnwRZI6p3e(-YgwrDnI);u<&AH-M()i(OYpq)PDKKUP<Qn<LS*KoBd4V0K%Kh7nATOP?nuM?Ec6X*tPn9+y?OC3P3C#~`->01KICbktj6I>XpQpUH5P93R_=GYthMd#t^kZ<&MB?svYgluDPh{GRvAQp#wvepx;*fEt#B(H*~n@+VqagLWjKgZL^gH8V1IOUvbD&0<tFL&C`E0XMQ*wfrfq<4}MoU&MLp-ku=>`KDDpZRSR#nrB_oA~@C}U=ZR3(FDrCW0{`=?ujlOmn8M0RwFBmHcQ)Kn6_t>1<BaUzRHcd4AAytCtOO<pq({!I%~)o1{U>b06P`!nrqQ$C-0c6R8N;#kTyGgTFVs5^GrqvfH7u8BpT}Vr+Fx~@DR183*KPu+oOw&90FiSlS$pYW(f!uKpaeFqf+wuZ=rYmDD<|JL1~6^aR^3WFJ^u%b#fU)=ZaAd;6trhHcl>E$m)3fQNT}QXJwv*?^^I7Gcu83%X|}boogu;)v++Zt9A~c9VWu5mO$ums+-zOM8L_jVHsip3PWmshb3nT0Uj7N5FjCK8wopTwbR!4oG(lHcjE*d19^#t0T@)+KH@izk(%A1P-KT;$yJQyqy|U>&SpB9W@aZysCdF!_FRG+%S)T%&>GK25ul`hSc(`7RH=-i!zf8Qda(+J72y>ZYyD!j%^ZwNjytLk3?YVVINKg6n9NuNE?Tus47&l(PCDkuua$0^>U7u8pS$X-MbE5#RSl~F8(A^&hCnDgQa}==Kl_cofwr)r<nE32YqK^Jpob|#KrYFVF-m+?3nNTdd830Z#2r*@29G{ebZW1c?9}dnV5?~hg*}Oi+X9P5s5!5cxhYZ_nL}Tv9=$|68JUF$NnjQ=!@B}!+oNI4OmbRbX)1TN!>hU!?up3L9ckXN>8{d8jPkDWu#sOLXOh!i@oJ)aETpE?n|dIA8>iZ6mrfTta)mFJT1BbUS4^^G-GoRXDJ&#9viL%gJq+)9vpg+k5RID3oHc>jk~n+=4ja1mPLu-HHy;3{yGXU-VI`;g1TlzkVjf{eO}b=-$B!U<aw(<S4kRknW6YjxPZJ$p-n>XqV=Z^%Iho}>e%|i!65TBMDFcL2GJmYrW9p;XT6wrtt|fl9+qbrhJX?IFce8eR(dXT&+Z~kJYT2D$?Ryg%Wi{MA*^p-Vr(2*^&NP{(+HI0&>B9xj8ln7dv>>q!>d2CsZ#_+KuBB^BbeWNtsmqLOlIEbzxFiXh-I!U3CpJ8(RLo9o`>xD+f1cH~IF)Ed$!8eQQMR2(30mPH8fK8&UdPj}BXAN|`2ilm@<2$Ug3XpIvI*H1vt!wf^Oqk$$pHnxjkV{aL$8xC2bp-5xFPvum;>>&pJn)<VT26&BQ*9aIBJdq>jdPOV-VT~ut75n37^*gCz70yWV&V;BpU7_$4(?@zp)EIBRrc}a-7J9Ku@yd&azvqn&xU9PiW8Rr+Ot*!rI>K56|atJ);H3<$iNL*lw9o2Z84E!;Apt_1MTZYGaH>;Mo>yn6?c44*kErOVztlb)o+8&BXV8L*w9$Ej9#m_zCGVYF{26TR^n{!gK>=`V8J@H^>}#su@xUl7MjXiakl07|5qgk&e2iW-Y)%TDI62ojnUo7PPa{vK?yV#1w;Zd(z1L7%a|6lOh8YVu3qgmh5ReZl*ATG3%-xagd$$qk+%7!PQ>mSUuhFy2FdTSx%W%3RK~Shi1_T$;1S?gc>0?8zCnf>qw+`knUDOyePN~V(VgE2OnqRuLfq!C1}ji2r(~oCJ~eEcBYx^u{Sr?2}q<^MYpOF8y2W`8Cj`9W0zd@;okjS+)WpY@EA}wZ6U)>36S=Z)d5k5TMd9jK?Pc1zS+BHPXxN#)z+%dje&@r%y}+FWLnmSUn#GF*$FQS<eu!;paG_AZN;{r3nb^~$g1SlHzP#wfopVHViH4gFSh~GE_Ows;33j<@hh-_=g~Bs<`GW$ChM{NB;xH%BRVF~8e`jClZ-yRt}3T$?H*QHEvqbM0sv+R5mcR`p$W!z?0aW+#t+a)zM9x3>7&f-IO?lL0jpozll%pAjc`Jf7d$htZaZowW6P~=p(I93(D9UsXJdps_P3GF9c~k*4%LW%1eB<xSFi(s^3>mAPE_rQs1yykR&lb*vK(_i{)$HRDLYiOYYRALfy8LDfwb+x%nr%*-5!IAX%7LwauPE@@)EgL+9%7Am&T!~WYWyM6hQSP-aS^BNgdZz!n+@%-0fNkHzB*ss=ESf!D8oB<z$%KR~5$hbIRo_f=f=c@kMefSUr)LG@tJ_D7cn5B1KE^s9}ru^y(I1Ylcl}TQV4KG7@}vp+OX0I!;|VaS0aOh=hkxw}}Cc0-4`4iu<c_SN$#8SiU{I<wr*N2*&Zf`#Cksk<@fPVeK!jgKdSwHL64dY>h8y{e&5pL=hJ^d)5A`=28f-;R(HZUP!P>ufh;&_=aSLkD9tGDio_<5`>W`4W3CHT2)0Q=cXgTgxF9jrYO*Ko$M}ies}{A3M@X8XRK&5k%d#UbVDZE5Ui2FvWf#>ohEH!&m|ZFSpm;1a*Gq)uWlAwI{jkYQUVDVawN}H9?}u4C(s)>!IYa6@ta}Lz;VkAs|IO(%<oc*ZQTK((|Qh8vbzD%dExa+qSJObJRlMiHz#zOt?O6SZ47MLOn#fnU8_Q}6z45MoyLsB#T`ufDJ9I3fwtT7S}l5xr}{78#YW=AmZxex8z6|e$E-I6+G?+IT+B0tfi$=)9v;+fw<#`pT(>!PIL{)>aaQEE2zh=)k(H#yU7MhHg@HFxa*4*ud)d!sKs5nQ29b#rM8P=R@04K)FVhxxwxHnMsC^u#zMRNBupQjbf8xj5v(JC}^PgmC7iUV#!c{F@8lR=A?Qfs{Jp~||gJq3$<!TYO5RA^R%fE$kVGrHD5z0j~Gy_(&nc0t+52#w2OI$qO75KKEdJA9i>+a&+_Vi0R>3rY`I{O?8)Dj}cPs&ffpVzx4(BO6PP`sk|??n~$bzq1y#OC@-pZI@xzSwy;^#ZZCbJ=BH%Ky{iubZVFgE(G;$I~?g;J5esjr{grXMY5QX@)YwitZ7=J%}hz0qW;e-?z#lY73kF6la`JJsy}u8@~Qmt^gHY9b0}egk!wk7So+q7QuPZW4?)>Ui|Lvjz6MXglN~L<ntFleuc|l;mYrAe_6&?C^8H}qJGDIUupyY$&Yl+mR{D>M+*O)mDduQ4bLx27a#F}l8xVh^20Ct%OBO;P>yg2g9bV&ZPR+V^it<QAFU@=>%)T)s@V?nW5@!Y!&;*dc4Kl*JzQCQb$j?#)5lrbiICPqBdaIVoF<LeEPJKq$mow<N1I|u4}xt^(K_Y{<gyJ9OldZ*<&EY=<9y`=N0gH|L;%TJfs7_GkQ<2vY4`*WBMngJyhg-FkWt$f6)am%=vYw_2RAA+7^rIU6VIJ)P{S6cgcH2U#cr!MHH#FeB)V3T9Mxz!EG7Af5jJIvsvQfdkCwiZ5)Z{-dziPSA;rxpIpjyD%`{X2gVb>h6%2TH4jy(wSRm<sdLmz{!}WHZDF_R$w3WU_%NTt^Q_yB+!vfVQ3E4O5-)VUj6z&wZdHykyI7qVK*+6X?#{@D-B_~OA!vRKx6E65g2?H^6sC2xX#cdo+l0?8Pk#^xcFztf;n1)Ko%SiP^%ZEK+4C<%d)gI?9T<KzzN>$P`k6h}K__LpGq$jZmy!b1Aa(4DQM#8&2E=MEoU5?Hlf;Um+kH*Lpwg>Ux75i|hzrMUHC9@hmG~&XrQk53<GH;6$K7cC#M${2_(~w@#{3cHU0n;FnRIo*^v{i*PFQ0^NmvrhPEdbABnhLkbumY-yVGyvcn|&H>!WCIM)PZL54X2#1W_)DIhYF~_?dbA849ODjTJnxcqU>>7D3q2GHSk^iB+F5s_IZ|g;(zYr6OZTpddN)ri`)(#f*KptkMk8JzL~hZPA#_N!{se3G=%9`-)#K$?sI)bbJN4-WSGMvO62Y+ht=ferMShNi`jp-xH6eXOt+i4DfqqYUfMtvLTFk(TWc2!rY&hu)Oh9~Y3Z34<JTxwz(E2b+Lj|^Czxy#0&+*fe$a*@5soI1Ed&I_tVb<>+%3~=1znq-nx%<(JmwtDYqW-cE1|6-T;iGknM|Dfm&6(UB2GVfisDja+JP<V8OQJaDZk7!b$F*1-1I+UtM|m*MQD!lmcQUt`6CpMFkbLjeZar;r%&4z<-AgbX!c<G_qJ?-aQnSKdL{H90nF^V5K$dt%}EVoFQ5OOFO`V7TE21w{Zf7<{KS{FU+XV?Drmrm4Hds|K+Nq63N2saPye6oy=k+hTelSSS4296Iy(DCgAfo<#0GmI@B`PYp!Cv8#QpECCo@Nmwd>TX!wm?$Vcak8nQzsuz4uycK68$dBb!fA9cS4s=#U1E%v73cV+nHKBvN3|?@aq*9HMdTYa+Pzz#pVXM8IMY>y?S%69_=#S(32Vq(Q|Rv?p9(4T7#Q>2$aNzu~yQMclB7!8q-K!esy=Y0=nryfCm{_&5RbBSRiJ;;aED$~G#p+m6{FN>YvjplFsOCnlD&Mggn~2R9DAcCQ&I8;m0^o3r5eFf6|5bA~Enxj@^;u=vI|!x4075(HfhI`G5Tg~}g{`&@lsU1VXdYNFI`<?YeBo)LkQK}@GHUDMWP>sD(PPohG{7O~VJ5+GV0p)U?)@bd`cfK59bpi9LCm!wL;29VGUEluC*Sfh3_MdBrIqD!B4D(yW?pF@0w&$5~#(&jPokV|kR2y;Vpx_aCo><BOrWVz0Ui}>6LOdS_8gN9B3kD$-$@{bpbmEclaC1*-W%8F)`te7>k44p9<1euv<&5fi_+)IPd*`79=;Ia|v+rhiv7+FZ9HG>_v34~(j!7z*)2DO&l=1)8mn>R7$l*2wq*z#Sd#|W<SqB#JU9>y(LB2DUTufss#nKT&iaigGHyzKd>HV|C|B5*!5pI%r}UB2i<N7D~u^;|MG0+{yTAo<3bwz}yXD~)MZw|C6ycGyI^$-0rUvS@!fWdOcwkvqypoGf!!nj|ax`RRw9LzUIshTe{$ELUc78*qQ&XUhN%`GicnUZV>scC*sXO7$8Oa+HT&40U1xy|O^vb|sPAb$WWpv!dBmZ>3OFUCll*u*TSZ5rkn4><Rp0(FlGV3ogh3h|XYKP6x1IRWC_^JC`e|ft1j^m3O3awcrl3=dFMj=$U{$V+bgQ{Mf=I4G-fuD4oS{Dl_@3Eg~#hO*T{;=18@~P2qV>7yxAl2`2byEZWAlnvtXg!AyTTi;wfQcH)S_uADnix3?Alnwt4o^<$jrZ8<Y7;BDEJ)zQB!pYNrTrj*~^pMF8krfys*5*rLhr9d@(>@mYn2$Qmz*2^N{<Fx4hQ?(b**B%q(Npgni*lGC-{!aQLjISjZDUu@gt(4$Qv-}BoO_O)8y`v-~z{RaG(TE*MrGYT;k|yiTV{jC9C-XZwNC&}@=sY-g*S?x$36i36qh}6jIEtv6F&{PT6o{i;o3sxz4@T0-jCcSXA$`}A3Q{?{x@*oqfT!H>U?d|J&ohIkMjQx?8y=4N9^rQ)9St7VCGO3PDG}@?*Rj**lJ{SYLWD<-rrITomhL|#57#J<j25QJw>Sai#DL@JIO14V4IsfRo9FWP#pn0XT^Jr;Ebiyhb|s>-f+o8>-<Kx<NLM?DOMFzpJU$M;)SL+i^)>f=WvY<U)6r{k2@I#1OSzgS`8twU9?7fwNXGZ&$%s;-M2vPE$pDXdURIkjaH%f3#B;;vS*{-TBu1Mp>*eM#0zUg$ice><c6*XafDWHj^T|$QdkHPxvPf+#ch}0~<PDKANh|G?dAWfN&av0bP$sAZkL3A(=4WS{4lKtXDP7Ua=kJ;2V8fIaCaF9}bLmXmKlRCZn_TLYd@a#aP7FDLG4VwZ``xL{sLSjej!WQJNsOl@*KPV6<m5Dd5{-X2t{ypG81FszANxqL7*0mu`F%#<{!$xta}_2kEp}F@%GhsFDP#ZR%#$ME`2Y!WI&PBxcCr_=;*<S4yu47X3k$o%Jd;8kv=`Pls|Kx++@2^sNL!{}!x82+WboYL76D^U#%BbUNqjJ{8H$;%jIlxuBq<ZUD282=S(U(QfoCcBB{OAD!;JZwR`}JzXT?M}I`I8!*}hvk2051HM@v-c1g_W~IHpm{?s*LyA4Ow&qk&(?KhgJ<rx?tE1;3>oKfW&sD=1}pc!a5Gz#+w%H0heSX)wt?wgWDK+egfw+0Zv`a6HLNVYBggtTeC*fVR7h>u*Dk0Qe}?ZE>ZNyXwMrx$uQw2T7zg&TiJ&CqBBhowBl7SRjfum;3^@+uItXwXG*xJ5LeX=b<#;=F2Q)ny;`^ph#so%|QfEOfTMO98{L#NN9E#=g<RQQ8T6bRE2;5%9#myql|h7T-puE@NET}rg9J`nFy<%Ou_C?9|m+geD-ldvYZ1ko6NtHruewDi8bt$T<?@zgGe&p#!+?`ks243U9mN^md)`@bfGVnB9F{K9~>YsHqo}sVeD)lWc=z1l~1ojMgwtM;X$N!4F9ZIrp37^Qb{>nB;-Yu3WG?pgSu09;8&_#y*Rm1^~{m3BRgG3swZqzhFdW?Wj(h-sE*cfij$TcQ^o^STM4RWarLcbi7#NBpqAas<Fil-SzL+7KY~whWwOMKvqjuhpij&FE2A0+Im<WCvI&t}GXg@s*3Q%fMQ-GbeWVMhLe3*32?YY^`*cqOfvk*No_Nrxgwb-_DVqF3*uIh+4I+yI-E7AT9KFfI)}hjzl@I&W%P0gqS59I%3b!||XmI4;n?Wne9JZ1~WWd9AJSJk=@jk9;#FS*dY7K>qn6~w{^vdV+i4m5xk~4%5c*TUK@$Rs=@SBRt<WHn6X=`5!xe+!*@GWF`(+o?LVR7xW0Y0!XR&Lgh05ad<WKT9BEH7@D9*L+6%EI*wE)=QDmS5=BsEOy+vl5D2Kic+iRs|9mc|hnZibD~m>i-_111@<R;*e7s`HqtqZNofHDwM$;YMA^bSF@ICb*GimTn@*;nhrt;(PIzX7$0Pesy!+q7m#rkP&zWsiBsznGC8RtR~j;4xXNn?_Y~>59I5SGmZ&Iop8#2<2o^nv1~ra~M#(Ap0x{YXx_IWpFs6-x%yp)_gO7}Hj7LF5AO^*-@jg=Hh92xZ>|svN`6)Q7ysrU>@(w0gWL$!WJrti3XwgqTMc>z2h$aNt5B6wwQ5XQXr7s4t<;Jg0`4R3D{VCOXE3OuO2hdYBj^BYC!@P$N0B&(2;GCxDv&gv#N<&#o)qv6#zMzi4XDL2gxV`wbK;VfS7aw~QIn$(RKvaA@5voj)m^V{lcaR$<cn;he@YiJ3fpCpF{LR>cV8Tu#scSQ}RU9|6o;u(fWWIhmgrngE%GHX$eM)Vu!hL(0Nxf{0x6<Ti9ZTTWF{v6rv@C3|jNtLt97Pn((Kd-5uTt+@Q?xd7wV8;yURxmsa8tj00Od=c!qP`DHI5_CqJN{JY2y1nZp0-rKUrf-@Qqp7iU#<`<4p+=>hEf$PR*OonWa5AOiRy6DDuKsAvDZ4TwIHs)xy9kxLlEYVy?C;3S-f1N<h`h=AwzP@QbD`P*bvm<x(2U5yKqD%(GsDF&yDGU?|LXsCMxK(T&(U$yK`5N*vR;$LDpr7uyCfz+!1g2P3eRJ`(~DS`VOy=4)wB!ES`*?oFRfX(7{`j<s|1lJ^4;v1-$CjUzxwmeuKu`kl#=+xCvU<ys1fpbOz~N-L(GK@ajiv4KKQWh;y8>0lOpGjw<giS3R=UN>z@M-+r8gIFf^G+pWG-#OCqheWrUA6E6%#(smJv7&Rk1-va0+1NYOAI;1mxZ&~L8D?!ApVEJt6LdQ{%r(p?6ro8k5ECmn$HYX4TpBg`!<NoOR59q}XM}rWdlI5aC@aRa4wVmS#vDU$LHYv9B9-zdI0Z6mag#6o_O|IgRY@#?w!KAbnnKrOni}~}$}qAX7~r8IIuN(fW20$xBjc$|r|ZQC4$a)LwE5Uu=-43bI#)u%=mA>{)SQ3THRpZ3DenZ~>M<ynoesk*I4HLoqPeK-@k`udA<8Wt+umZX=|MT)$g65W3_Hh=5}6y={--<C;?QCa!^!7s@umCeqBhCuQxvhy+9<}EH2DPEnFgdyVAw<A&<dm7Aav;K@Hpb`VR~DPR7s*_mT$~#r%4N(8sp)@4U8}?u|6zV(sFxA)1u>vE-!9^i&!#{n#&Qz1K~3+StdXp#S-(}Tsp#Jf_}vT6)Fb)I)LTaM^BsV;o`gIKy#?l!$Jv(^aMv}h-phmTRh9+=SCnX<*?B}QJeul;l$=7Yz!``({G9KJO@{jHgq2BuwZD(6rgQ8XB%h*x49rXMwTsl8W|7EijwYx3fTl<uZY=pV&W?Bq-C&Q<^i&=xbD$$%<@PcoFLpFic0_mHn3FK_DP_FiV$VHZcW<Ml_0iD$(#bBd2Eq7ubJ<Q#-Xf4NBm}>9k6d(m_cyY_aw|s$6#-aL^wE058*{;;TsPS<3twTYKC&d4h@?L&lT(R1!(y6AWzT{3mFhRPPrs014~k`xXdr;*WaN}m4ted_#>JhXmKO3w@JTPPUpk#E5-!t>9^{XOPg5kVoBjf3(uGZxREjHJl(N&x?}Bh$J*(R1*Qx6k9%2IfdCA8Kx{baUs9-ScYkO?hr_YiZ1VIP8~nhL7?;=qV}K_uX6pE04?DE(KP6ob4UN9TjSYUflbTPrd+fpKhmYlOl+{g>BcHsw5k1BE=6l<*e&cZ`p{JPczKFgy74|9xu~UgLql=;TZi3U*c~U)%zIx~pl&#60zuI@JyLhKo5WOz(0aQ2yuMwC;0D<;L@>L!#QlbAVHVM=i^x9YhuE?q&yS=np8gw!jj(7$=$s)icY{UTaY{wfbv9Q~nluAtU6QK4XB7#BHPNNb|T7X<}{4+~5jL0^SOzVMi<paA#{~`KvLTA?PG8W8TB4MxB)T5$hJ^OmFh{L^VL(b-3M>nyO*QOzU^14}1xHOWk@p`TZRlM#OV!yBVo43pBA<%i%zAZl7g+FV(3M{h29>E))m`BXTvS5?A{gA=LSQ_6BM;C`Q{#_zV<!L+l&^~l89Se`|t|(QHQY(&3F|Nv^7CTadR$&!AR<F}r1@NPso8e=jB+ciSlpgU}HPyj9#o%qyV*X#1Pv7<XJ;1f_we^k4b+mnsF{NbJ5zI`5C;u(#1srmm>|9Sfw>{TR;H%4!>9T@<85Ke8G+CF0$<?u4E$l{`Z9iz3K?ca4iT)Kc%~xgwUpr7z+>2^~giN$D5{bYfggnFNwe8|`*)8eI!+~dn$b<yq2KAO-0A}vy%WCG!FNR*+xDLqBSjVH}O-zv2qCHqae&Y~ogRFsH{S>>D9eQq(jqKLzY?lWIiY7`3VX%jf_f}6_ZgqsDEAyudTMUM5fi97qwTd-Z6V9qkP+=L&2g~L#s37SMGt<Ii9%o5Uig#O-jdBjVJN;pgm*_`1ZQDNm2r+U}iJ8K<MjMGlq<h)Oas==L2NcwHHA}Q*lb>Ols4x4tF(?$376pBBquzZlSX$D#r&&VZU5?5LnxfI+FDRZUR1vLA6`&91wm`ck-?yeew9WxkCc`Gny#G-p$~AnHT<)kg28|<j$j@1L;98UCA)&w)pGB1sjGN7Y+J=sA>EI2&CwVE7duskTr5j5BTG1tlqP}wWu<a^<LbMSx1;#7;pu_nC`p!T4(Uo_Mm~@Yt3aUE4EUO&$b2;a?@|KoHFEk0ea@qK|QzBEl#=|(mD=B%(O;JzxFV()RIM_=!GwC~ODnzPd)33`4IiEEfI-}&5r4g`48WN4~mYT(pOvLdC@{gw}<XSF$K@tr2C#lKutHeK|Vzhi+K7Vh0NXrn8XK%lA70ECy(Y^KRadS@t4e4I1YgUfmGAV~eZ6o)c%W8cp^PbJ?R|+)kU^0-K1<kBk99084$lBzGMQ{I|!sHrx5Q=H5G1APi8NgF52=IEfwrA?Du2G1m%cnf5JQd%eihwe?#Er}vaXIgOJL#Av3p)qCnqY5p#mX^*jBK+N{9cym;I_#5h;XA>)tVEp3_adqHT1v!-jn|RH~&5Y;Qw68u3umKPM(s6V{oof9p;1ORkADp_w=+FwR`r{M9L%^ReU;F3;boZy#h^?{U;D=@{0k$tPDGx88bUP<&|wcuI82w))YR#z_8fzLIWwzP3>Me6=L1&rnQYElZ7F}(_ykMv$}T1ve<}8vSM0jRhxXsP3ushizn~Te|qN^Z45^=_)M-@)x_pi99$1DK+qF?a;;4w)`Q$%1~gVFp)d<!sv|hJRj;T}IjsN02ikLqvB%jqisk8sDZsXG8f7;a!!7b^y6xj8>7FZwU1V~g24V9!x5LW0Wa+Y<YJgXv)Rg7=6Nr~&|Ex@AWLDC-gl+-sF2SSbJBA~;zJ;Qs1wCiHs6o;)pXe!5(rLwylaLS|NMM@P7f&0(U(<N620TTbSfL1NaBfjzh#N^bH^?a@F^Oa|gY^r8I6e}z;iSSEq%P^MS5SQiWfUWf=jO4m5aq#@HatD~;AU`X$>VKV1SP7_aO&x?#-Y=l&=U&w5I_@IiVpBp6qC2Ud;||q<#|)&6`i~xBAeiz49Djvj~q07zR*k_gY29f!O?AM#?iNUS&o9GfkDfcpUZ7KWqCgLSRwkw=;-$7g~PMwoTH9^MDjLDJrWU~6X;qI&tdA|Ty^nu_)kAkM|zU3iDGa#ISi_BzE*wtuIgx(rI;Nbyoz};U0F^+oD#P5N4{33km5;)Z1Y8%VnA#7T2u<W98pLtk@FbsvJ+<<M=0AGA4OcUejS0ouD4?+T$_04JkJ5&^BdZw$sD$<c*(bzru5A8<DaY<dz`Dx0Yir<D04f!eG%9@h9_GObr?%{;H^Bl5sO~qyE4%U*U^r?b@&{#dwvaXzpIubEWVde^Kdu+#mRyzdA2r-NjH!gSD*MeTko2nqZ$?v>1-px8h94fj3Qf2kZ&|?_lGH-9?sYv_%p?ghe!makTBkGnc}fNRE&{+cRicLFQbqb3@=Hp8zoujD_klNS*0btD@-h5$B!_PB_gP`+c-p)1|Tgste}M~3UUEOlCubBRKnOhW2n*Q^PPZo179qs(s{Y@E?DMyVk@##m@~<!IGafp={ED2eDOWbzXzbi5%Cv39T97r;=-jAnms&hAcG`5j;Q}G0g$lEBh=pw>XVhZm>qqBFT)`!HHy4^(Y|pW#b(z1Cu;?0M~VT28Xa=_w$$`*i@T<(RsV5)Qq$g^0s$vK$&{qnF#-30LUwR;k_dt0WtsxKc)vizqtC5`iUl9+5-$~9v6w_a&31w-B)@JO+^|?-p+E}22=b5oX(5E-KO?Dohag<Lr>1`mPLv;B+}n{dNxaq-79%%aVZO5!XXoqc*<!q|V18Kx%;6J-V}n=w@|c8R1d#&Nqs#0y0SrC;D;cD7qEwUcog1>p(cDFSO8s5D*Vy@g@l)yitL?GM_`0ku-?f(IP7T20eOc{)_qN<t_Ijn~@h^RHu=>@Hn?_yUmaJgNWbpEbdwyoVCYMz*p8qUQgs%n-q-pOsrBCtMT;psWk+8^ylV|gavl(X@&*l*^SfW`sgQ7Z{SFqxBAXobe@d3<0!lfF>yiNEqhhe$x9Ko4fx=<Wef#-;{OgwX>WiAl!S?RM8EOE)}K*m^>k5tO()Ppp4COnX7ihSKFZSQ6s$jz}7C{u-YGm5e~GC5OTqeRO|6nEusmS{Uj-S6SQD|68}Qi4wX*CpBxD=(F3BTKZJC0fZ6tz?Ookq7)|3^&+WqO~abd74(ov7ip!{@9OI8fJQK_cYl*vZQt{H;%o$p$}W(?X*{*d-}=k%aU!`X0zs{>NI5fuAnB;%6-KNiP~;0@enyTgB1ve;~2U(gYqNpe)g1n1NENNFgg#3Z_whFK#gu|+E8z<pgPp*?BWyT{$?Xj)^iwt^q4kAJ$JL7JD=*g`Kx+Pf{m=_bY|dW`OiPq8qafKN^7sFD6T&}!fK`{=>*>XCb`tXoyo$_Qm5@-{$xgT`Lk~Ol`RmL`uG1u;?-aE*^f$$55TLoJ4)iTjnfMDWesaEvK1U_aI|r|2?fo{LIjnPZdMYXE@suidzYmYJlaG;V<y@RwX24|%?U{aK>3ElTT%KxGjeel&_x#~&k6-1S0f(O#+bs80gG!B#RQl%l&e0kTU53x|7>voI6x_xKi2K_%``-E;!6Fx<oLL)FG~{lM)O1fQ~j!7#2OBx=(($AN-d0|N3rvBH^m5zBw3c&i5aLPCFx)J2!;-Vp=29%-{ftL-`6fDYpdkeu3q9!kXPLFF8wb*O;vvLXYs1SBs5m~p8r*PFnu>TSo@oM0wxc0Nj3+T$A3x^2$$psElUu&9OjVI;{$C6n;I@}4GNM3{cC3+r-7`MnNpw%@y13oLNmlQ9ACJYjgss>HaW26(D2)s`k2H#A8tc2r6aXi5{zM9{iX-gl{w=rs_Vn2Pb;>Q;mH&s(Kl*_`J@7DK^~R2;);0(u2ptf*u_;8jB4L^Txq0s7u(8k^AB_QRIpcfWZ(sByoe`>GesO!&FpbH0^?cK^9B7Bc{ez6H0m`s1)`41XlXe3kcH9xjDs(gOKr&i`s3xI^iF7wXHJ7?SESEi|LilMl<2tKxL%P*F*&Lo(dJbdYF$gjr`f_>a>PDO*x{1jjJ%8EW%r-{>?ZqfK2`0zyKDy&jU#X_@j341Aex=zF<5MIxVAB6rP~+hVKfLD!OdORVe|__k;h^OZC+bZ?P!z`#YT<|h<~@J-Kxjf!I11K3F9FUz_q`H-F>8%egU{{`3b<aT@Y0RT+;wo)RH99s34k7yDoNQVj|N}tD}ObxgZ)*5Dn|VQJjnj*b%^Ghcs~fNiepcVB5Wgz<$&vQ=0vm0GDxC5WoW9y4ggPY@$jwQ6&Mcn*i5NfNOpSaCtrv0M`n0R<@GUE_Xyc7CW3`1}Tw1P<!}vU#ES+c#2dI_)SrGwwswL+`6=;ioFfaOLyNw^%c+k96yks&0B`TiyE3N>MAfD6DhWM=tsbn&nDVfKIq%lDSU@ps?nSI^k2aA^*xwAvQyjHsg(rNM|Nt(9#=p#)v2}Y)OvPm&dMXMzU@#&N(*=i(mB8+x@L9??Hh<&58Fv77RL<}<&bWYmPsnQ65Wg8Nji@48qtf<eY^Qup^*qxcGF@AY$k*xKPTK@{pqOl3zs=R%wb5LB31I9i+Q7OWGAtq7{xSVVo0~E$xNl4!?<M+?sc+|J3lMr`p#wAoHMCgBGMfXng*h#vI%g!4zq&iz~TTF+iQAI!AJ^f)Ot+9F!3yg7>KFD1e;e42)9&zUY{r&B_2<kNW&czXIb<m3hZ?~-idYoa3(lBbJFtKD~};pO184`9za%pAQ*0S_4X@Vrtqul_{7KG{W8fj^NYte`fvZ0FUopCI6^t<`|U^*P99P%plw}=JkUl+HWve$cT}nG9CRX|le)tP&8m@V*CJb!46xTf<Qwy9yk&h|zv)d8t@XjhPb9Z<xcz!(_!d2vW{p8rtgcqiGoe*A)%A7fYxR2fWPscrO6=018is<;cOD{1iYNc9lnD3wE<E<1e|rLKAu;ZGEa|%ZU?58Ie(fTyUT<5-Uq`Ig^Zl;sA+27!QGfgT)U<kj`xDvr{JD?lw|c%?1>nEF3v1xHZ2Y_w*6@s#`MEu~_t5}h$sc3LVygz|)@)cCfE$}raQ@R}|GQxtXqI-5prDL-oX1@|<yJQedXSFlRcRoxg{P)zhVzF-#~&6Qe^_+<>lGdU-N&v{`918!k0(31{9z4%t~&53v)uSJum<2*riV=dhmMFwU5Zg%;ZTfGFRhL60ytR46hf@2V?7Lz4ytds+}7~Zif)m2y`#e%vXR}vDJA|vnmo*Vw7*Lvcwi@!cfDv^)uM(VxpVC$G9PD_q*=h2haU(@@SgCIiZ_Q5p-CG^Gha1p=}xbp8-^x_)oxX&bC@Z8*T>R?R+50@rwwhy;lkrjOahvyW!8EZWom^_7ba0W2bi>}f@Oy!0tJgaN%14DEc^cZj}>k+PZjTXm4$>a2U7f~RxPP$<E&!FdBUmW^PKT8WspVy7}H(3D65)0G$GiJ1yDC4W#O|0N%YIC@tsZ#Lbj*9GeMwfh`L+($9s>+HaPS0vUWli!;%Ht09?2sP*P4KST@S#_G?E#;B~U6)XvYd)g2~lvA{~Q(8}jEs?%+<0qX~t*PbAX@u}Sr1_}1vwN;f05-i`2BAK-85E0<{=I~4={KjBum_)00vg^TW>jqI;_jaf96((h@5WrYz)A`9QseVmVKWFwqWk4$++}Z8;9S|?BI<gqrIA#2R=v{3-N)tS!Bd`vEm`B0t7+iO|S;~yKXG(i>W59e5c~*_+$sm>QQrPdXnqfjRiD0w=KH=1<AUSAU6+6|#a~2g1ZR}w`%joA3bR$%01jA0C#8~0Ihr*W1N5>*#f{fbYIzXeAM1dhh<ii8SkW3j{$P<|xK1(JaAM2jPmFzC2F#hGIfzixcn|3mj@Hlu~q+3$rrmHPpD%FkU%HSiChD6aSVWFz7aaf(qj_o=F2|q&qAji?aq^0WDamo-HJ-YLbbk>H_hQwbcHa3&CxuoN5vvKWeHlro05%!R)I;(`NMnos6CTh+%!Zcd`QJ6lY11;|*oOz5*hg;<=_I)7Hf$1WY6o9#-xY`~4cTH~&dSfXoZUv!@?phj-pU~9Oi;Yjlv;e9tdnGf3#1hO%%4!Z%lxJW0j(xi<IRK|eo_$D*=1B?v9hybJ8UNkMZ^z7l`Y{q?<@T~8<zR3qm6s<65Hxztm}(&odFSHBB(<gNkh6i6NpDQXm56BN@JFRvoM6TAxDju9zw@RebVI~Do4w(#Y{$cS*0PIS;bV&Ddb4qoZN~rbiM-R9c0g9Y^bWH9X^|KDY{V}s_Ce=-T?S3(fBeYpok1CRo#H_h3B!af$MJYvTKK6{=l3{VuLJ><4@?P80!-F;1cQHZoaW0pF=xuo^`kZJHTeU?Q=7{PIWbcZkQ$9Tc8(&;m!<M9;5xu+05)GOC#qCIgL@(q?(Xq8CKL>;1xUlkt9T~P9L{EMd;%TxDOxTQRwm8|>yUf7xj5)SKLKZ(PsK7F4#mNVGM|hR9HN9+AU2TE<xD2pm|vDsXbsE%Ays8@0NP0m&n(kp0>p7a&jA%PBxZN?#IO^X;HqNPAb3(NB~kvAxHKrog>C1I^PGb~MooCmE{)#Qn|UOBtm?V`r%z>YKOq%jcV!H<rYD~=kVe?rv+CcrrkpFee5=11K>yEac{9dWTu@1^je(aqjA*qxi?yngr?#D8d6o~ly_TS@%6;kF6l*Le4jzLPV>{9U+<vJpXuIBni7Yp+Wx)_JTIyw4(KnCMn&k|vUMTF~Aa~l9bTAMz0?fm>{JS?hhtnuf=_?8gO-2NOj9Z=INd-ouB6dcYA#t}hJul^Wj^Bal=Q~_l=otr>@MD<m_Dl&IQCupd9en^Z$>?r#!qAJRIDkQj_chKOhew7d&dBgJZFvG`1kqydwY`9N5G}CeWOULZtczGLpE<l75*e0lp+IEdk-7LPS~y?ORuB9#{Mm_E@^zeQzD~A$3`0){ns5`?05l{b^^Txdjpv`NHnnT^A>E`XmGB4QE5D<>JvRT#XSNH|d^@d2Vus2~<(oeQ38Qk>K31y6>@&g<$1(O0Q<Rjp53^nV+Q;Jqw~TBmb@`s{|LU*u>a8uQ7w8{WG3fI3G{(>U>mRdc4|zYm#eZ~F%#5DcUsmUQ9r<(Foc%(e7o&73eg5Vricf>1g>n|+t~>(dmXNz1y+<{o>)X3V3P!c`HN+M@f&qw<15R6!loD8bFjA)Fv*3)jz?*6E3&JA_mODg0Xjt+6t`qI?ywf0>E>fBNN)kPnvKu+}B1I3X3|%t?LEutxjH<la!jv*w^15iXy`1qUtEwLP7(*1d;UyA=w_|dozGceF$*hMJ+3JdYfV_I8OS57bS7;IGusf^m<mtd}EN(kD2rmpD%JmOL%Q-TQh?rYV)2K?p$uu2U-FXX{DuY3KCfarjxu-2(1l7UcKrZEwtgvrOO$#m0lV>OEEBFp_wn(yUi~BItly)oQQUeZ;Otf^3#mfOGB#-mwy`j+l*~4sMOhv?fObi47*08TGbDfJ<-K#0qCMn%BOvtqY58Qm0m0}$Op4%kx6RU1-1>w{o=?IXsX)e+Q{d9rEL#4>jAb0AO#G5pPP>mQf>i(}GhjYC)f|YebY*}so$xn@$gr=YsKYp=nVK-<*9)@TXW0Q>)GH1>-hTY(BX;|RhoC?67M}{j+4=6K?#6Pa^_U{~QxXmh2JY>2JA3Xr&h7%Yk@Em#+c%!;EzmjJMC`8pBB1#zsEGg@K8y3<Ld^^Fr9t&qg+&fO?rkQ!QO&;4!g+zrNtU92U&5$hab|hFdy(Q;sY&Tt}n%zx+tg+pqww*XDOp$3=iHotPJtjr1Abl%*XJ-J&HP@fs<n=pLx7$Oc_O!>ua@eJo#TpPh0lfHU%0u(J&hJ~&#(~F~Tr7qD5r=uMo@2Q}5CMMYW8zD-)#&7Ke+1Sg;&3{o;0%!*cZDo%1fiR3Nvk=+;U#u6yYwPL+r!|$GW$F#V#AzpDBP~OdJY!bh}h+fKW<^=#q@wV-dEc|I=f-4YOE;6!K%lKw-8P$iv))Mj4I0+{+Z7nU`@>bMB?d`>oG@vach;x;H|2Brc0oq1$hKpM>e4Ta^vrmtTMkW>7t~i-wTB?O#7m1S-n(T&5YR?Uc9bOE{m7bS10QL{xdFN)WWxF*|L`ip-f^k&H=73N+$Hg9p)WjIFXTv@HQrW5rf$pOoX_H`}GoiUY|Cn=owQlx1?>40LGMz7;LB~95(0&P#1CXo3DbF(MBj}$*x?F8pdFwCINw{ojsdkz*fUQ697s-rXvrr?oR{_pj=>a(`asD(-18|Sx{5CTwdWy;b~8Y<r5h`BTqp3JGAs@R;<Adui%mXcmkhL#PVyWdp-`i1s~UFqrmK7yUSUX!j7tkS$kWBaqK)vpo*<60!b*wzq;gli%X88h~n{o55r{|O+BE1%&=<6O19MuaLsiD&GX}MIR0;+ge|rEaAdTs4sO)+J8cNld+<6ZN&p<Y|6&38u-LzLdk<=$x7_6N+Aa>Kw?DKl$e~M}WCwdn6R4{ZYl=7<syBM58t~wp68>Cl5Rb1aOv@D4L2f_`1cog;V3#UX<=BZ~M)?Crv%NzDOPm{nYTprKM#cdl$gRuaL1eE^_^rCU$7xXm`8*k}6}KVNzA&bro^<W7F<N0%r6FJsiW{VVH6%zJ#PMtoM?hwcLVaACQlH3{Id*8fws^x&(?hv@JfYgsNre<8S{E=nX@tR#ng=G+?F_o?QCvkbQgvPuQ<R1ek!wZ;)vBEe>){E9(7_#&UHZjcvo+NmGR?Y2FEg5lC_{#FD<(2<>QSGFGgNW4+il>?j&K+#Y*duY><F7f1JwqmXX3FnQ{|g(3|yX2OC2m8<=_42saEV3er-+S$u|?H+_bSk-*My9O>acZ2j_D@yjoh`MImn<9QSk;5OKMupV)%oAh@U_eZcT6#9h+^l;CtWo*SU44vSq85-Rz3N%zADAK&&fPE+PeciIsrSd9C2>^>C5Q&Z~Ytvs?NUL_ml8Z9wX1o+Qz|MsqI2f5zTiYhxCg?xd$*4zt4qwG2K$Q&p9sjlr(qZR_l{I;x0LAmaJuRGnVf{Va(i`7U#--%q!ljG_E?-Dh+=prvsVYFBbdnm+$=y!=U46e2_o@xvh`2sLvtTF0NJMqJ)cwI^}FQtq=Z#^$1Cv{3R$voa0{5AC>B%BlrVw=NVIhx^p&Z2C_-jh#hV2R5eq^_bCj}^ppmNhc(?m6QW2;VeYVJBHa=@LRKn9y;aj?v_`tc#``oXgT*3>4{MAw8c0;$!MXhbOz+?#_&nptU7VEzQ%N7Oe2m?x8d>ua?Ie9wnY-#ZjlqAX_m&B-@h3Fq;SzaNQLXT%4W*?0^4sfPE=ItWjbuqRi|QvqtuaoWPS@H2qmmTP>>|o3`TTp(Nvm7K|czz_Y`~m17P5w4LEJT)?e>8qN0b#3yH165$Nph8blN72O(zcFJ}<Y2LX#N*qR%J%$?|!zFBT<GI7#R)x4s{mMr#>{nScTZgud1#5tXCuYFag&hlzUR-!=7as9m@R&X>Jh}@HGn6^WZ$Y#p*xAEdf`_;rHvx9?IB!{aB-pyMFJgYljIvnA?)7;u%&~haCPv@Pa7~jaF!5uk73i6rHW)w*W`YOGMH!hRrM~E9Uo;~l=u2PJ<E)f7B!1rAX^wWHsT1wv*bNshd!t)$t;ZF`3zvkbn{$N)QD^XQb4oqjzSTJ40%G@jTUH^%jS~Rz?!fxz72_fPKRzk#`7c%kr4(|f^q=^P@xG#B<(x086A`IQ0%G{vbOh;^uPY7Tuenvs_hvJK4Z7^{O2&Cj2NC#!Dw4Ybei(t}YuRfqAIOlALMZ>6gJ?IKSolvj^DlNwojg6T@l;o5bMNZSOyg?|ITxE)65v}@niK=!`)UdFa|Vp$W%UwH2}BCfL~2>Q?D?k{hzd$<{t=8vZ%)>mj=f&P<V*6B5yeB961d)?yy2tDZKQNREL%RwxqP++HrL<!IQ@De!b%L9IevOxNfV@UzfnZ}&<Yy?#78D_<7(2~@j7+X#?D7h5?z+AlU^hzdHm_OzKXl`$!u=I2zKyRPsqS;w756;WHR4>y!6R2JC7izi6F*_`13Z&1OE9J%<p`?i@dwwAFn3rF}~jd1F9km?l%IZPb+i+nOxBXu(f^EI4&$zo<;5p$__S2&nKrjYzbiD#8rf*O6Yfu6c;)JxnU}HP3)P+8J3ZJg`J~{XGe80c8sC5zzUX8g%*QM&Ps9ho$xTh0gjV1PK~!dxW|fD>Il0g`W04p5+iiI5-x>H?^<8Hc}LLxS@Gc3&_FP|gqd9ej0(C_XV?a};}A^s4kf6yy19S}s$sBBr!x|AIYEcRu;Rv)y~Epb)LhP7UN_Pd<`)BKT(106YA|r=ZnJ_JU#sPH)|iaqTP~{!Dp*#BG?HmKh>f~e87G${*Pj~~1eddT*=M#h?toN5DKFs}4vG!^s(NmW#9Am!$Y6WmnY!cI(F|v7ofeOUoX!%RIk@#vuk#mU>At-@DK|*4lNAE)cO_#YSiBpdi-NucH<F|6l?6Sk$7OLV=WEqzUqk!FH4QVMM`R9a%YqD}0^lT0fg+tdd6~UR-)Jsjn89kI*`%@Y26qChOfN8;R!r=Q-$5-w$(EpHOVFHUxI8<GZf|6_HyznVrT@+(ltd%hiwp~lXbesVE1+p2|JtIiQP&#x^xF)vSz6_XRc_@sO8gRBIkX1^WS^RFXEa+iX>EpEE`M;RJn6;<ODYeJShlZ(E0Yw{GHaZ)$j(r`+<nt$LW^7UZ-4BwW&-1@1|ylV)YHMe{G`9oo0rEb*Q{v7+9?SK$3bEBFoObsPLczOPUpfCw?j-fl5jwvWf-sOev&lksCl+vQp_HsdzL~gV><jIc#JcT>->yo8M(jC|K$V8Wx_Fi=5qN072O#RI-C5P<Z5cr-L4C7L@@l@*du{XrfhUR7uzW0TX5P8r%Q3jd-rq9Sa)9b)xa$76Ft&+AT?QOKb)+jgZwz@Ab;YKrmsB9L;&04x`QART5O`t$6x4*&6S@eiE8m55BK($<y3spj*F2?HlSG6lgs91$$wV-tPA<WQYit;Vbz=oPLKS$7+?Qq_B7vnr$$Ztc})5IJrtyRxjU{yjw`*?wEF-0H}SKc|FdH3dt#h<L#kOz1VZWPdv3QLkcl9%r|xz16p4h7r&*Pc<5Vr&qwww}D)6qwt5IMjUZW)M`tL7YmH96>7Io-aeVu9Fh~T{r{BN`adsYg1Q}oj7D%0X>fiK|+tgn4U>0Jp7lB0E{IgKcppZ9=jm#$*__3nB){oMzJ59sfFnwUM$c(MF@ct<IMLJ1{r+u+BaVN>a`vurBa4Vh#4P{_4q{_an<%uj!o{{7$kWbxIdZsoKj$IM;Vk_{WED3M`oYDacSA<A)W0&t=_89_kCG?3Am5oC|Us6uiWj6pTeDPWYcsM|iLTAow&?VPGUr%;=)oWOC+BL>Ce+d1VE<hyf<!AQ&cvE@>9xjtpy07FOZEOz27TF&C7Bii<c3-W}v-ngHaJ0`2-m1{Y3Ida)@S-sRO+aZ)%&Zv>3f8x>%8&dTu8RS-f4|l{dXqgEKPsdG)OR?V1*l#~5JZ=^qIrNg-n%`OC%g5T!w+x=Q9FL#UD#{yXSd(F4DkR5}tU+dy9_cIAoCLy>4I>~93XhYfg*v)#3R=EjJOM~8ovk?NS9U@>C!N7Q*$a*M00>sHp#_uT+F5~9QmXo-HLdX(Lrgps{pqTU{&>`q&-CbH0anB9US4|8JYsXfS%KRK@tFK+uu_>C#<}X+%QCMWXOy_pi!RR7OFmZHWM9~+^QZxDUM7e@Zi}7EM>?0wlYt|S9deMN*if4p&t#Y|=4{&!i2DvobsjaKh7V<Awb-MRWRn>pU2bCd_Y7G%mN;q#OQI9XToGwji!=G}e;($3Do+zTp1I7HG;n4o_OU#DQ~BMM<!R6Iv}Ac|W~0X8AO-aGxje<-Tjgnu;{Z=ul&3Ar)BgJ?PtOm_)1Bq%$z%WIv43L-rSf$Cs673{WB(7rv45<rC8G*m5q}y61}8teo1f_Q=gdJl0Q@-iXR_(u`px>oezRr2xw7B9ztwO0oc+>o){p%r9`=9m8w}MH`%~^pvTBQgRLyt_PCH?U%{UamZ>(@>yifYT4oDZ*jBEkAN8G{Sc>U28<9dHVXG22rd_Hczs%P!ojcxy{v676z!f}n7De#Vl*+$nKBPQG;6G;7xrEc|l)JJz4hpL){)bh6XEeHCJF7r19!*RG2c^7r0Y+(krAm$OshrEiX0@>b}lQWr<%l2m<n3Mhc31LZKVa0Jxh*x0ZGGz%so;2d+hqJ(%=v{`zwUvw{(_cBzml~xT3OX*$H2`d(l^-p^xp#ub_+fZ);&kUGYcLawrz3*6jl~+Y|9nloJ_jfmk|`~)cv5d>Q$3!~*Pv=p=@tzKfx2hkkwNxU5yx;0uSOCzrNsJ&e=um}W|O}j#V|juw*R-b*^o>#vy6`>K1Lhlu4K=f`TWK%H-CJaExk>P7N>mbWr&UKW8SOmsrl5tR?#aHH+Y@@UWkK7QC6f7j~Ot?Fn^p^1Ew<){l;y8Yn4X+z5tf%);0dEUb;0e-TK|7o7d}2)_HymW9LP>lD9r@E{B(CqZ5~IHoS8sg}wfe!tRnw6!v`dITF1kd##n1?#N5G#x>X|7@t3+u<uC14GQ~63VTTk`}9E!OUr7-Qc&234`PCOR^b2EL0o_9ApV}hK9j2PGYWhAA%#7cJ6WPA6Mu!dvey_XENo_By~D37M)SdOU$zke!qKuu;=mc2NbV_G>6nn!hXp?zNYP+NweShg4D#Xgq5s5^Kgp6WKV-@8-(tzHe*-LeGsI^%OTGm!{Ea1l%#xoGOK{s8Oa32y<Q@Es?Am{yWY_Trk?cC}Z;@T=56P~^ERp8^1G1~(f=^`Ex6yRV(X>5txLi5WUir^h(6XW2UY;Cd^U5vhhfpk};lTQB`98ZgJyu2j+rS#jlSAlrb4uNFN}aRo>Obu=#k{)ro_8cyzxWj#zit`+uNW&j^pMlBV+n5g0h@b%WOGlmxe=4`HroDeD(Xop>PRYT3b>`u9*GWLpPi(l_N1crpHNZ9Z&6X(cU08*Ln>;`xpU9C^N)+ze=U~r{r`kzJj^mqy=tk+GFCX+|NWC(a3dQezTDs+vfMwh8vZ)YP0Z$7X+L=!2C|*Fv5iCi5cgo!R1<!1sT9+?ma;vc3ZH<6Znh%Dj5*|MS)w+_N4(RMhg0PBBRB*<;XD-eQFna=eBx$HN}(8r)y0>yLZ?qnwam!nn*hJ%a{4UBH|sl_S~ffhU=$zhy(Vr=34f0zPbPc;t4I8^p}TeFvLst%<+9qp3=9A*t4XAL<}#_J(<5uekgp6U?<S{CJGLpDyqazWR6nr09NCZ{dre5Fo)xz}jp$+5|Km?HJa`!?sRU{-iV;w~R3r4V8hG}M(t}GxBckNEkySjMF-lAyzKPd0WEEeL6-1|t*K?E|m2F#lETVC%1KQ%4TF!Z@j_}&D;bH}P0{?;ap-L=#9iIni>{W#fA4*Jux#6QIzTyMBTno6bW#1<ZMt;dhbEhtU2T65itA65a<0*$oxazpdCWfO3^ss_)aYuH|gWGWeJ*?W_j-26g*u9_Je+u*^cA6>M?@^JWC=~f?IcXTM5Z%Q)3)vN&3te;Yypn)JtE6r=M9V2-BLsFV#iz5Gf{)YhY}}~$0Ff}I4tZit=+|%!4sV8S-aTDAVc&;C8>!Vb;&Z!&*kn4w9Z<Qlrr<Z5+TM`U4G#+Nz?N=X@h~E%gm(I3UG7Pir?R-@@mmAachH=)*{A~9NzSBBu9G#VAw7u+hcy`N89|5SBo5$fo66CPnlnLn7DqK(O?H6<Ds~D4x2qF6jiEKB1~Ko$o}5rx#_)IGL_3*zf}1@K!Y?U09>{bv&Vy(ZaVB!vau8k<y2ET~xsVqwKtkW}rL=6BD^#6#nFEr<^QU#{&ZVm!e)d}0%(u(-VcUnb-%wp*<I?nzKH~f((ZMXkd|g1%Nq<*IGobbB;)|PpfLF|IjJu&X8<8<X5LXJ7tvGQg)<DDE2^0c>FOHsLZVzrlncFf5qDL9bz856Db}Ub&X)cJ)jngz(6Xr2QGf9&4mgjLzQs5q^0g;Jr*L((RA|QmdCT<k^gdm}sj=>DfN>{h1%f`+2Pd>>n(7g>CtqI*P(g6g#(3Kq-z~Rz+zD4K@Ui#4|6vCkRba_i08r$eT3Ew^(kLU_;GEFI%o_c{HvRgW89MZLErJX$ASJH#H$Hdhp$pL)-aw+1>YG0Q6R%?7&2EaUgWl|OPCJ-xumB|AWjupnD`N+T++N=eF9^3FKauIjX5D4tF;gvmW08~3zf&<P`y^6b$DU36QqJ)oDm;z8Ra=ADD>1W<&&$7FRkr$W8{vg8Vv0TF#F54^M^TRXL(AS+X%#n}xOaTA*tyb3Yu(u0P7+;%bM9qh%3m_K-O)d+7jOmRD^%;~;EG|}aTQz>wR-u%ZqrlZ$3Cu!10yoNxXJm4G7N`Um`b|68!!26lVB@-<8E=FxI{G=p_FCpg8Q|HL>29^~G?>3(SJiA>^+t8C7WN8`2zl=J|E2d6<hPzH#bVeCJr>sLUdwmucaq-uMaX+C<Xr|?hS@Jx3M{i2mI01!IzwVL*Lqla6VLb<AZ#uU=(MhXHs8<wXu3bHc72@pfTGE}?V*Bs=AA<I7{>b?eL*-{dc?c;depwlc1G28v!!L+`p%xiX|i(^A#&kA`<OF(*^fVWAzpH9rt58m4oSwFb%qEQ18~`1Vw|*A+Wqb*SXn6pRi-xwOtvZoY5;?XypF)0cmUlvY~;ZS_uXS(hJeoY+bjI%AA>fwh%H+|o7>d{d4e-}Cj5j+-dV1-MhwV;lftI{np4<%$|ROO9LhCmg#ZbZsdOD3ij*7_EdEk`_at|hjl_*%nxJiR_M7dAr)?Y*E(mCwxX?)pEFKLz*oeAiZdi=qK-`vButV!9mV~uPBz@KRv>EJ5y3(~*X!n=y_Pz)I#b<(R{T5~=DoLJjW4wf_-FX8mY<W4?+@g#s>S58LUwT_D)c6g;nLtI&|MTfLx<NI56h2t&z)*K^jaRUcR}t5EhAwa%agIk9<rr*c9t+Y5z7|!K5b=v2Vl)>+)Z^Fp;o{*|(@SM(v1%+rxc4aY7$`Qhc$A1e$`~@1A4Qw2wI5v)fvJbITtZxUL#j@C_v^{yX1n8?2u_cdF`!ZWiI0pFTEgJGuUyVtcAJ6IACk-B#<txU_0bSWOOq`dYjf1PEluc}i}!l%h{8S_bv&u&kk4`Uk1L(@^v0ad>)@?orxhX;5WO-21S<=in8cx3;t8T;Y&zN1o=5m4(peAD&j>k`1VQ~957XB<b7EG<7xDy(vBwxi8qS7KZ|O*`YG<~B$DsOLQC-#@xTkbX&yFLC2qJtDlSaUEi4CrY08h%l{0MAG+~PR_<y$4XcCYmAjPhlv9umdXTab}fdQ8h_M#PS>0GCqG&*+$>pg-ZdO_wbQ@AbhUDT;*xj>z$53|ei|#0*x@7ozPGk!hI7w6s;NM4o}^)}EtG_pmbzf``3TSGdxMMj5Y-J@3`bj<aCQrm40)F_@wa_Z0v`m;%tmi0+3;8X%ql93eVZg4v^Bkm6tv0%X@}vUTkzvW`VlYuis{El<5E@Mgdk^`ZC<v?`~W=G74W_?3d%MM5d)Lww`$HYo?XS)B<6KEJkFfkXaWTEcK_hyl}-@)3rr`I>pgptIovHLmkOdWL{7TVcg1#di(&(kiCD%$q*A%I(1TcsMhf`#oPVm&8Wluz9XQxs^jB-sjyR&vYYETpFBjlGwD2PmANU@|@dl1F!u=ps=4Y>n3xl+w%?P12^D_V_fPw%78N_OyJmk_3#kK(_241y)tXqVI4(t1Fsn0LLNwu+hu#4C134PzAP0+v)@)aMB2wgq{x+D?}u~XR=9qyu((SDm+djzag~be0M9jeSYtZsc{<tZ-MsYJKT}duL_iZCpiOoS1B8~0j3x+gM#Kp0Jc-Z3w~#U((DN8lLYs7gmf&u4WQ&<WG8;OleSpt2<lA2|Uf%G_AZ%BQfsaXhyb8-sS;G0QZ0B6*x{V#4@J{|Zw8U`?<dhx^G}0P4*vv>=K6P}q;3G_j-UKhW99Wvs9S`<#x(|*mVtjnYZKch0A242&?sFV|h}%md2)|&mk4Buuvjin<4MmzU%4qM1FJiFb44)B|!7ajzz;&hj2ypr}?CcT8cAnsb8CF1zOFHi96PzJ|mVYbH2_#zDX;x&EY{wUntb`ybawjk|6j@=$>=jEL#Mito&>hA$-GO-Xpgl_q(`*h3L0lA5BMku&iN{=CSQK$D(xd3uKvbc6#Q<-o$$W8Qu=+5^^MI|(a~5MsdO_iVQ5m|Ol?vFm>DmWM+JZ(!T#HqvG61G)PxQ$oVu4hh{_J8XUH8ct!EFa)d8H$)f3AaCOpLf>z$wFXMx2OMkt5Bu4gH(~){z<1iAWyiMo;I0bmx0C?L561M>UXQ{$4Fc@Fk48wLmg=I%Ng2-y+&U3{Iv%vT4$rSTp~QK!~PTHJVNufwpx2RKix!u5h599#1wa?H;uz6TXI@r_|v0fb*Bf+~P-UUzI1A5||gxfDL$QJ|`!SQ&8h??8<ARAU6+PwmAPqC|}aTc_j?;^hc1lIscQzU6N?#jT5wqx3fGm!1&-8!=zjqgzWbvgIPeC=W=;c)0pa2;_Z>=W${#}Gmdga=_qA7dII*ru(XsX!Azex6DD|36cdu-`lxw*B-;}J5C>g2gNWpy_Evzyj=&p0c~cZ@Owe~IN#`8_;l}mR^ZKZHeN>0T5ks%ee#?ef*9W#t^^j>5>r0lP=;G^x7As9P2noH@+zV(&W=vHlb{~i>r>Y{Ej#=i9p)t+Xuzpd0jp;WZ6^sYo9H6c_AaQ$)ygho}9_73G-=eK`><-5?z(M2O?L5J0<^o-v##?s7wUUqb#I<SUNZ48`MR0}Z_T|8Pg6?W7vNP2wEN3&4y-P?7KoQv~BQrl3C-3?GyXj#*W^}V9*MiSsOCL5|Ma?mo^1xkAibF{ClN5)Oe0)^l^%9ugvy7>Lrvp`_miHCU2j(1}jLFU=6%vdH&E@kAp7smhcOIkHDy&96BwWtu2IjHMLG>7>;yYb7cnD%&?{pwdqQw;3Y=i&`&j9f~9RI|N$UJE7KA$DtzWH;Bgi<C^Sa;uvi~<Kig$hfQ=2SPr6|vc$PhOb_`WTU+MaIGkhTH(9tbZ|Eeh?cOg~vo`sY~n*k#ioTZ^D}9GC_u67l6~W2?0<Sftyg?HPdYdpsbdcD@R`|vYu$RxTA#CysPTs0zAK*<IU?2A<)ep+0AA&<2#~Y1ZabKtDe#PQS^*Gdd3X%P<&1|=cyUZ)8sli^_*wpQk?cYWE;eRw~E(e^DW$C#fMVRNlOg#RTu6!_Q@iE6F@ABm$)h=30)C02?_;8u&{;iD<<5kLNSCT51~<ZWn8pR`;GN_f-X}d{#6g|9$%MYSa&bM)xI8liil6ft2-1PfV9kE=Tj{ZCf8pXJ;Qd7n0|B<sz$N}hYaFu{zdJr^z3FKi)!mPS}o!=uLY$HX>{bUm5lb3i})bog{OV}wCvT1hGlWQEQdubduh2=91^0Z{p8bLt(Zy?V~GSpKJAXLcu-&a$zSb?rJBE)MQCM#g%Hgmr|!~s7zHF~Q-j}zJA~sFYZtK*aV-N`B~jL-NWAH|lebBr#}rSHJ(npHJi>9l5WON#j@Lg*+q)eCa6ML00x)N*%eOmi+z@LvoMpY_hl1w$#O2Lvgm?bT!P4+lc20X4Md5ZL>z92$e>0l-+X|4+1ce#tVaI9>G*ne~Fz#&TlSaL_UD@Fkv$8|IS3SR6oC#Fda6o3}wW}=y;)w&2p@brj+}@sCq|uYCbOLy(vE@S`L+T^Lb@Rz4SP$T(q_qe)*?oK7R|tj3wjDE$YDwuy5zA?3_sJ};6!huBPG=k*gj`v+L8YoT+(kbstu9mTk&)v%)7|s5L~!MtSWTy8qeDpo8Xeh20?)cB5pbg;i2!1TlhH@&7_Kq8I<#e_6|T9iCh*2bfKRzEBSAew)u`2id96M~v_HdUAtIEaN}(4V3zi+9a)ccf!?y1%7>v?W&%`amc*kkyXdWAgB%>6NGhJs;D#zlQ=IRC(;fK@p{0R_*d{n3{msP6PFdeHsu7M&em-c5kbp?9G#BM(E3>lrlHdA70x3r!R{!T5<aF`WI^<dkoi3HPBe&^d>K`6mVy=+eY>r~2~kP!)#Awqqf<f#DA6GL!N@n;a7Y?fLyc6Sc9)MPcXjgScE+gIsQ{9!Y=`c*cDE3!=*tJV^XErw_@1(h-*Hkm<>eOpPPzusab&*$s1$Jk3KQBRa;CQ5XDUGky77DMB@%;-A>H2RJNzB!E&b-krEyp^s<XHgr+J5uAUbcu6qthj8*${Q=pUMo+fNR71VsvwkUZsQIpZ`wU;f+*c}k#e6PNpeqVN*G0iys~S$GsmN+nqPX1IYO!4<&5T21cd9pbLO|5oygq_p`J*vC=v+>6g#D`W~$*#UURnBVnuJA77@N+{jBg4A>cuBS`SVn3EW1#ar2WTf=Lh|W?XZEm{)=XD?x(!Ly(|;2NJl>{{cwQ5+s;mq78;>fCS3|-D`J8;>wc7^>Eu0Ua%4`NGl_D)BFAiFIbj&2roEkK-P0veZf!yhZ|@b>L7|h40_lfvJd-1%1;Lzc-BQL@q%UB)<GLKU7wtuxZ(=T>qhCsIY}ll%xk_dXJ>#RSM`OzSP?YO6mTN0o;IZ9W}xcjp8^=o7*B#pg1?T(qRKk=j}ZK2ViA7_!CyB>O8g}$&8jJW=buuVm3A=i;c7i7ph2;1R^zQV7ucG~Hp^-}HYCg3?Q3fX!Irq=xvc4zj|Wv?W^>X7jPJ`#n%6Z^>@Do4W*X3wND*HCO|xy>F9`ulD{lS_E=JBJ2BQI%yWQo@5v=g-$p$8fd=eoHA(aFhta+TFWp*1Zhxq<rGA*vnjyX!Bz-UFmDbG##KG<<Q;+jESmrD4#Wv}Bk!bZ24-8)j8Jx>DoMN+708Y?bNIgErwI0iB^E#5O(!`8VoHN)3_9nFu%3|ZrHLhoDVnJb~=Y3J2=`+hEjZpJ&Dpr_%kCQN}lR*(j%y*CauM!=zdV&>VP)~G~=p1`V^1Dp}IzYlg%gMS~I{-ZJ@(14-0)C!IkSFb%JYK~ZrDG5V8r`TkWqmKM1y?(Dj-PU+LTkm?aa28WyWDg40vcuLgKZ_sl3U{A3w`3$VSZ+aZ(G+ed!a0F?_Si8i^R85_u9yIbwy-T;L%-4qy>ajNK%0c@7H@dY8>#lV9>p_}^>|L+w)3x=EMe^Cf=NizMy_Vd!J4|8c1!bRMXOc|zStnF9b=%%>gIU5M(qwNV#*cSUoFcgc$X%~zHN|xLs&ZP7>~I&Gv`|Xxo?%mj%hr2LD+_DxkuI)`}?Be7;oU*dYah5^NVy3Hvvo1^x^V>{Q4X>kW17Pg#fG>y7TJPO)dp0He1ibZ1|eh{uT(Q#5kH8RL`AA2M1Syx>m;fm?0zD%I--wsz0O~Z4(rl1KXL4K^y{aU=6ZguoB2Ty6!~yltJlzY?CB87p?4CKoXKM4?8^7q?i$*<oBgg?<7#MLwg|w77YL_V`gj2?z?!fswFfBG<3Nmyg*1zA;$zKrzprPXnp8n)!(6nruj=Zj0*IpQ;`Q8q8llq7?HD`Wy>XH`oUY^nmRCw!^W8B&i&9Vuu>vGY$MzP|IUx)QO{rf2cMKvVm;p+SF>k~rKbMhJ_g^MyeDzmq@9UZQ{T(yeR$=!7|rv@e$|gX3bPSDBa+TtF@R@Khp!j+n@m*7QY^?rQ{g^&J<H5rc|DT+2Cp+&#?S3r4?SQDI|OBKkQ8=%{0FZPZ^VE68*fDY|NR?56K)3CMj(;6@R?>rmw=`>?LYd-?u+kI^Plc7OMI7a-|f^lbfbRVsej~iMAK6z+@Ke0c@1Dxa*!B#A%W42m>8<IVx=GTpL_;6Zkp5Huwl`X1ep^e;mK^V<t6=CDGBT`LmZjKMdInKwj`wqYd7y(FeyF(cB^DexYuOg5BjUb&^TGwTjUxsjq1@ey2|d3S!gE;2{t5%#Af>qvG=hsrD;-otRRKy&rS_$vOU{!-PEQhd#ous=WsK~!JMwp0PbxmFzcFu4}6zrKItvj>G3rQjgq%_^ZluG_ccfrEA!_GD#7+o0aIqW0Mu=A2e7D?tSxqV_y9QWKwHl$d8e=!W5H?}AFDppC#(f|F=+~xJOTPq_LzYZEaq(_WD=k8jZ!bfM}~yRKS+N-Whw%7x`~69oyLrrveP{Ml<#kCc}K1AwjgvrJXIBk8urX3mmGyr@Lq$EJyjDw7{kcOZ(;a5hBo-Yb6Mag-X@BrlkvJF6>+FsvMef@k8(}cl-6OHR|BA^8Z=#Ldm=Oe^_WhJm9>y(NN8hdgoo~(#qY3Zl<k@@@S}$TI?7|-O&2uC9|LTQ5Z%Z^7qZb6BBdo-VNz_$_v1Djh6+eq$<-vqX2pBCIGP0hM!Xz!4_TgeSHe?2_&HObH_M}F{Ra1KrBn6a`)Jw&udot0DUA?EJU29cXzB!reR3NQQKgAo9v9x%c|g~0#(+I#UNc(63E=I~63jh0wY5+nFwC2fI>;GhO_S?usx&_<Cd2HsZD$4@3CS&Ob?jr@rri}OR;pxv+WJrlZs^13$n5d^otzu<6gwYgh-pvT+oD&ikh#}epw$yV!L#hOYb5J=BHTu#+ok-u8d5vqC$)lINeRKD7TSKd;{%<V9sK*BHUP&ULRhNxS|BwQ2UOQ>m3Sp~Om((n1Jj0M+k<c>pMA%Xukt|pI=>})A0DCH(j1%vvi&65b+(->zh3)_@Aqrduo-@xSv^jGYA=bK&M5{a)f@xf*ZdymzJmq3(k5FR)wGtbiAKKJP>ZU1?BWE96!zGPt$m%kjO55oJpjZv$6eW4PNrGI-iAvBY%<e1JGYMq2hjA(B%09d*vHRu>GA)Q{`8;y^(7~_gvJPj1FDU(d>i#`{`5Eg-P}a4H{f08nI3wO0c+Vzdf~`Ybs&Z#`ccjr9nC+qx3?eq%cqTtnNZu|a;Ws(`(@dpSpFOTw3YgiWnE%OSE9I>bnM7wD{tQ@Nq)6_70vznJK-z7uH$?Cho7qIfcY}An*&TN$<D?%_~RMF@_Myz-{7D|#122xQ?xT%SQQ<Nt5Mk;;Io~Iml0yg)2$^w$Q{EUw%|dZ79i_kbOWx4{f*Xb{TnY2+E6Xo^)AdyB07Q`mn%!(Re~-)0fV7jCw7mdg(l14NpBNs;zksc6H`I*;V~BE{1c*MPDR16DGX)Up_xHcLmy0S*g*i891P(U!a+fA{%cCrMjOE;iB=rNxp~_&6CdgMgL@OaR+^MtheMv?0mVTLij8srj%;1=$`yD{FkIB#kIF9R?XkkuNy;<+oZ1D<ajxB9*U2KxsIp2AdVlZ$KPLLZ|As_gDp5$M#gAac3^Q|%tFUC3LFU;qDMdb!H|H(3mIY={yov1c=}<Br&R~>=(rL$34ZcO}X$W=8p{S-Y7FwZdGe!<_(UENPvKpIsMlVMH%8i4*0oM-u3i?F&)vjnm`%VZkoT$K^)zm!rvH)Irtc+kAEe8_A(7Q#EwO%{(`CK<pW^NoT@pNE2v2){c5vH|~(B3}6_8!qwZd`4sYOyzos%;c{+{c(6Nq2s8`@5xCr)QkX4B`#aQrP$|&~aE+(<O`vxMtfd+LiaP6yRiabu+OSQ1RMgS@C?V=b>O(wkW;fp8^fS*D?(q-vMqF3~y=9X<uMRqsCj$j=TQ3tb1?R?(Gs;ut=t%$`+vwe(G^n>>kE+djzX?j}VY-nA+j%o<oPUerOLVk0lo+5oD?%nexhpnn^)Dt#nV+X6(^Wn@vqpMl@z}uNfhdBSV1c&cy-U(hMA{c<~6W;i^Y@%h;aXoaWWdhg!{oRn;opfHt}@Nommsaa2@{%WygEElAh}MG_gNa5x_F7EBr}*%UPzFcIs>$+h{QXdKO<K~M?F*{hV4#T+le$W|+A3p`Cqs~y7x?BiUjk>K6CQ3^_b!8Lq-FmCBTon^=C&3><%0Lk1;`8=WY%oYEdH(9L2WCIeO%b9VZZ%cl`#Iu#l=X<G~Ddl(fr(bZTs*PL+D;$emB&SBQ&4N8h%BB-YrsP3Az5!r3>bwRmvT6)<+c6iY){?*C@1#+{_|9PjHMa)8sX6Uwb_#_;Go2;Uk4u=rGwxQ(rV_P09Zt7fdfDgEGcUtRX|q9GHtp|Qb?4ABJhGV_&WeG<o9^Hf1=})wX!&6v{j4|(Y54_XwTo(ZA~AULZ;Q)>R~IgrxWxFVg7n*K%=1P-(Y)Llx-!i$*E|p6pX|3e+G`{UWj?$F%VxQgb)uFY1mhDiO^ba33JenQfrCsIG&K8^`PK>qic6CDNIWhM#AY*11y(nNz+ks+6)wvh?z)vDxb?<zL7B7js9XU%X$di5GC0+>;hXU+<*Dhh+R{`#Wn074<;rnp4Jj~Rv6d~)yvd&iFT0*5Im9k#m~Myosf_dKoSWu>FZddYj_5b@c8fi-%XR~Y%Wqrtz(5K1@!OMZJ|(oC<Y$rLHuR><<4nOz=r!XE`ZJ%7pW)hhB*>3MgSTZ>oc0YZF3!r~FL+x%e~+K|r?RK~+BXqK8g{~_08c3s#TnMu7PG8)pi1wW;(Nv*N@I}uMHfWJ%YlhaEP5JDKtD865ps->yCeQ%AEO26YGY%s9tTp3pw?fS8Hqsk$iUZOv4bO^)beoOYi<?cbAYDdT7m_oF|pVJc}BH4!cK$X<=tJirH@T4+KB!WXhfJ8ZL^_=3%KTV8H#tL*-YvaM=ECF#%Geopx`hKztw%*^b>8KhfBv(qhh7KDL>Wbe5J}*4>&}aC=b_oT#wsu{&KcDA*32g4_ZK(ygw7Z&lGC=(gMpS<d1VPsKPuJSpt|cdc$I!(9t%%AmRC>hms7q{SNO@;tG6Q@(aL{BhM4#r?t(8Ta*OiYFXCqE(Hpv*8s4C=}Z<$OK^9P_lruESUr8liVcQ}2_Uk9>6!Jy49?;?2d8)V4mlp-k*eXw$>GMx;YRw(Y`dXLkpiC3G0m(?J85s*&L=(nfaP#;!rPW<it^G)X9MipX<ernsNLHVDkVY{V2O!q$_bbCPC_`Cxo{)wO`J5a4JnnxoQ@s@<kM4_Y!m4T_TKGY(sHS%!jb|-{;5f0_^@a|fUzt|^0Njx3kC(pF&VU@0M1}BPmSHSVqY#<3BfK@-sxE0Sca+XOsm@wb4a{zQmQbuVh3xearQNmj|sb#VN-TC*BICmTav297MPT^g07??EZTGKiDl8EJS11}N{J_Mw)nQI{L&@Vc>Z2f-twN#a8l5bqRZweni;>6tgT8aF(D1$@R}9&5FEQ4gWgsa_se09%+8x(YNV+SurE0`l(_pV;a?kDvZnaLQ*!!dW$b5S>nf-mZcA5w)=SsbG(D{AaaAG*PCGNASs}cJ<BXhM9&#GIT-Sn_*Ok<F*(FcPX{H69@N^6TSoisXPIu}m+u<kfHx*a*pYWCa;3V&)hR1~ur}qSA`e2rPz{n0Er@^v~V(Zo&baz@v5XlVIfmm`ekJ2pICR;Y0=r(9&z{3rrSWKm5x>#iy3!XEXSu3>7R2T_ds4?!j>ZgxBw{XsK7N70B4fm5`QzL?auBTN!iCj9PxL}lugN}#*0|?w6V+LiBbY<Mm{KoW^t5)kND>?;aP#6<m0Q^NsS4P}2Ax0iyC16dpfWx^l;vD6~C|wQMBZ_&HbEIV@09~l3h2Fg2nZZQ3gXR{_(-gRZrlk6JSj{olYCov*?gofS0qJhqKxbGyv`~FsyJ~2Rb8c!yF&Z-2a>>SS*k}mfcjeu_e37l`%u$vxv{vNhf0LJR^YRCksibQJkAKDjT>A(~w^SUaMCWc_3Np;c2P-LEv27M$9||c@?nw!7OuS#t)xujst}ZOmT2eJc@J3O4EE8b?j2BOx8nZ&AO70d4U`W~RlOg|?^hg!SyhlPe5vxg{e8(M3*3o3NQt>E-UyC2XsR&?UqC#uNg*S1LHjh|%)6VW+eYWr2hgz`P3FXj;s9276M-&}rMa6JRq++uU0aRLJD8nes9pXkLZL{zI6$8j|sb1|^RsU@Z4*9~Ybq3^1%ouds9WyCH)wU;IGwc(v!ap5yyk0}8ny)8{!<c8TkN+~gZM{Af4z#F(d&XJ(Z{<Oc1D{fn;qBk-TnK6HTsHcj+X50k`w);wdRcAv$Rd_(wBo8?uGuT<PU5jtb@9Y+76eiDB{Gy@3J!eOB;X)v$#-dKt0Wnv-OZ@GCa{Xnlh<y~j3O)*yla^dgxRxXh~c#jULXrMvk$vNfu`|eU`=v9$S8M4g7f!fboaG@TA3jBLm(VT-Zu)EVR~JdNITl7rx7ZRj+XtPG$6uVz@w7}YEGw{B}MYA;2Be3m(3|BnwH$G5vEAqJFt0)kXc!nSNT_0XV~!B9g&bzQx7ErwBzGUyn&uvyJ?tPAEKphFx=`AgVpfEsT?+0G0DRd*FDb~X8TUZ14;e>#$dHXk>@DxYv$+>GSJlS+6@y%TO(tKx~ng7bqHh_aIG?BX=d;|Cp@dZ8Ae_ln~d<t;tDlk=0nefC9O%aTc4(-jwtfML?_M}@ca@6_GjN11@#NH;x<zZF97{ny~HzofkWZ>xy^IFi?@@BIn|1?i^19?<+q0G*u|wnU#ViVva_vGB5`1l7f?dYg?Tmi-G1r<CUNYr`rNi&+w=><<SY#RH{u=vO)x7Pa79em7L$8o#5hMx7$;4#;vHTyyiS+nE!GIH)73*X1bP8o@)kfW9`DS)s&SjpM;cd*dRvg83DUraT|ybBQA}3CC9X|fde2_xrH2FvUYbV}Kmrmq<OkE4+%w(GW;&R~F|&H|2<^$^`NgqEn~dAc;>L-nbSYf&+_=mAE6!>Xqr{`F7I^Sf29UvVSHfqsVo)ANnl7N`;DHBIiZ|DMR$1GzEcA^zrb3IYO6Y4uh#GT12P4_-L@5WgVwh)kCqT{N(-X7~LPC@2>?|0HQ=O|rfl(+BnO*2nIZqkZ952QobKhMrw{NlylTZ$wuO0ao@Bwa3n!n<o9h;{woW9Nbo@8o_*~zwE#|dH!+fZuu;u-j{w-}cr{~5Cu@y!?`ah50J$Bq;DCAp_D^{<tqzUf>YfCuCa#CYy`p11$B=hxzJtz^@dz-}=EC%I@d0HViv!Cz-@XTNOdBRlQ+9qE4X>tLT9xQgIu11YI7Vgaq8SWPpC9S0;&ypsnr)5_%ySCNCBl>dy$AID2ve+Tml{<P_#1isl&G*J)a_OL{mL8oHja<HSQpX;9QpXN|;P=aLVJw4!J%mVi$uvBs)=xTGK9_7dhObP1iCrUM{8!+pV{c#OGEo|aenx(B}gV04367wsekk`6>sQ88-UJkfAoi$4^-&qY(d`px7#=&GM;1X4_*PYM`jfQx-E9k}KW-5OyL#EN5&^TwL3X=XT#ilIH3CbK(P{o?Y%ypfl_g2$;yS3)rsq|;b_WBr>+C7uBJ*<ypzp!C$(L&mVM`<?Yn{eOpjj-_RVBZl!zQZGzizn4_N|LgN!a0=9vA?ltdc8V=xUYZC=IQnD(;n-!Z!|Z)<jd|QLyrBr-gpJSDtFR{UUd)t`5yYA57*`J0O;SC$ND<jE)SrGmW*$`9&HrQ$S21j8YDjW&r4G3#b~j5(kjRedu&2jgg=C5YA+u&NhAAb75xd7SkE0pXqg@)RV20>2~VsBuK*~(<sN{o<&hH$Om?tcC=uap9Ff32jukE2V@0~d?D$*SZ#Yg4Q2&S-nF8%-JuuC6$ugI>B4O2K5;0o_a@M;;sx<V*!%Yn(CdZu6aO$$6S)@M)qyk$Ooakz2wBnl`J{a3%Lq6@>ro$pKV|Z6q5KkTdvUx{LELos|*6f>uKW$fQA9k`1SrU>5#bJ60vLhkb1KRlFp*-WpKX4l=CF)bUOkc`0YZSX2wOzpKj6jIW`Dv0Cz5HhIC&gOh5N8A_m4;lPiP5?a<T0Xs3*s8a8RNWS3IjDcEpQ0>QY;3PPm9hdMMJ|$B{Bd-O+eBgi6EBKDaLYuEK4RhkP6Sj@hN<F2DCLuBynDXNSD`d3OZ6TEm7AEi&B)bgIOpOZ7?x89`$ifgc`I>M+oqt;Iicx@CV~qF18V@GM~d)d?H$@W(ooOJLtldw2BIQdZfa_9Cs2=1B`XFWHoMRyjJ6d?}kS#;){c;h-Zl=P@{U9@JGP=JEwDzz$>IAZ?zF`6m|*OW!O7B2^LLcw>K9}<0$~F-iYIP$v&qWm-ePbkN8JFTg#r<gG`d6xCx`ZToT74Sa5^38-~xuh4@!BM{Ez{MDn1LDo?zzZ;O^h6)mTqi#IdMoEQNvIXQtLTZB|(8<X%0h@2cxMEM1SBGVBwJbuAs+IKErKNnP@;<pHMfBur(v|K{M)Y}{9Y=2T7RN8nSb3EjdGrlaJFR)~wwKwU+R{~o#Wr1LHOFd$BiibQ;8Q5Em-Y~NU-W18C5_)sYiHCTgy_ueMtN959)s;&;PKqCC-UQvY_{3>ABCPh!r=f2RDg?WkV}~wWnF{xdS369XB+o*rS~{cwxaz2kG90W*_SFs*rVme(VKzy4+iCL(Uf&+eDDHMfiB3O7zG2n*Mu>?Nw#c)!o7OZEd?aADEXrhHDnrqJ@Av*+e{+=m"

_FONTS = None

def fonts():
    global _FONTS
    if _FONTS is None:
        _FONTS = json.loads(zlib.decompress(base64.b85decode(FONT_B85)))
    return _FONTS

# ---------------- PNG writer (stdlib only, deterministic) ----------------

def write_png(path, w, h, buf):
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    raw = bytearray()
    raw += b"\x89PNG\r\n\x1a\n"
    raw += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    rows = bytearray()
    stride = w * 3
    for y in range(h):
        row = buf[y * stride:(y + 1) * stride]
        rows.append(1)  # Sub filter
        prev = 0
        out = bytearray(stride)
        for i, b in enumerate(row):
            left = row[i - 3] if i >= 3 else 0
            out[i] = (b - left) & 0xFF
        rows += out
    raw += chunk(b"IDAT", zlib.compress(bytes(rows), 9))
    raw += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(raw)
    return len(raw)

# ---------------- canvas ----------------

class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def _px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = c

    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(0, int(x)), max(0, int(y))
        x1, y1 = min(self.w, int(x + w)), min(self.h, int(y + h))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.buf[i:i + len(row)] = row

    def fill_poly(self, pts, c):
        # even-odd scanline fill; pts = [(x, y), ...] or a list of contours
        if pts and isinstance(pts[0], (list, tuple)) and pts[0] and isinstance(pts[0][0], (list, tuple)):
            contours = pts
        else:
            contours = [pts]
        self.fill_polys(contours, c)

    def fill_polys(self, contours, c):
        # L-FONT-02 FIX: the old scanline fill truncated every span edge
        # with int(), so at small sizes (9-10.5 px) a stem ~1 px wide could
        # truncate to zero width and vanish ("Obolon" -> "Ooolon", "A" ->
        # ".."), and every span edge jittered +/-1 px per scanline, which
        # smeared neighbouring glyphs into each other. Fix: 2x2
        # supersampling -- evaluate each scanline at 2 sub-y positions and
        # each pixel at 2 sub-x positions, keep the TRUE float span edges,
        # and blend the fill colour over the background by coverage
        # (0/4..4/4). Any feature >=0.5 px wide always hits a sub-sample,
        # so thin stems can no longer vanish, and gaps between glyphs are
        # preserved. Deterministic (pure float arithmetic, fixed order).
        if not contours:
            return
        ys = [p[1] for cont in contours for p in cont]
        if not ys:
            return
        y0, y1 = max(0, int(min(ys))), min(self.h, int(max(ys)) + 1)
        edges = []
        for cont in contours:
            n = len(cont)
            if n < 3:
                continue
            for i in range(n):
                edges.append((cont[i], cont[(i + 1) % n]))
        for y in range(y0, y1):
            cov = {}
            for sy in (y + 0.25, y + 0.75):
                xs = []
                for (x0, yy0), (x1, yy1) in edges:
                    if (yy0 <= sy < yy1) or (yy1 <= sy < yy0):
                        t = (sy - yy0) / (yy1 - yy0)
                        xs.append(x0 + t * (x1 - x0))
                xs.sort()
                for k in range(0, len(xs) - 1, 2):
                    xa, xb = xs[k], xs[k + 1]
                    if xb <= xa:
                        continue
                    xlo = max(0, int(xa))
                    xhi = min(self.w - 1, int(xb))
                    for xx in range(xlo, xhi + 1):
                        n = 0
                        if xa <= xx + 0.25 < xb:
                            n += 1
                        if xa <= xx + 0.75 < xb:
                            n += 1
                        if n:
                            cov[xx] = cov.get(xx, 0) + n
            for xx, k in cov.items():
                i = (y * self.w + xx) * 3
                self.buf[i] = (c[0] * k + self.buf[i] * (4 - k)) // 4
                self.buf[i + 1] = (c[1] * k + self.buf[i + 1] * (4 - k)) // 4
                self.buf[i + 2] = (c[2] * k + self.buf[i + 2] * (4 - k)) // 4

    def fill_circle(self, cx, cy, r, c):
        r = int(r)
        for y in range(max(0, cy - r), min(self.h, cy + r + 1)):
            dy = y - cy
            dx = int((r * r - dy * dy) ** 0.5)
            self.fill_rect(cx - dx, y, 2 * dx + 1, 1, c)

    def ring(self, cx, cy, r0, r1, c):
        for y in range(max(0, cy - r1), min(self.h, cy + r1 + 1)):
            dy = y - cy
            for r, sgn in ((r1, 1), (r0, -1)):
                pass
            d1 = int((r1 * r1 - dy * dy) ** 0.5) if abs(dy) <= r1 else 0
            d0 = int((r0 * r0 - dy * dy) ** 0.5) if abs(dy) <= r0 else 0
            if d1 > 0:
                self.fill_rect(cx - d1, y, d1 - d0, 1, c)
                self.fill_rect(cx + d0, y, d1 - d0, 1, c)

    def line(self, x0, y0, x1, y1, w, c):
        # thick line as a polygon
        import math
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L * w / 2, dx / L * w / 2
        self.fill_poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny),
                        (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], c)

    def hline(self, x, y, w, c):
        self.fill_rect(x, y, w, 1, c)

    # ---- text ----
    def text_width(self, font, size, s):
        f = fonts()[font]
        w = 0.0
        for ch in s:
            g = f.get(ch)
            if g:
                w += g["adv"] * size / 1000.0
            else:
                w += 0.5 * size
        return w

    def draw_text(self, font, size, x, y, s, c):
        """Draw text with baseline at y (y = bottom of em box approx)."""
        f = fonts()[font]
        cx = float(x)
        for ch in s:
            g = f.get(ch)
            if g is None:
                cx += 0.5 * size
                continue
            scale = size / 1000.0
            # fill ALL contours of the glyph in one even-odd pass so that
            # counters (holes) stay white
            all_contours = []
            for contour in g["polys"]:
                all_contours.append([(cx + px * scale, y + py * scale)
                                     for (px, py) in contour])
            self.fill_polys(all_contours, c)
            cx += g["adv"] * scale
        return cx

    def wrap(self, font, size, s, maxw):
        """Greedy word wrap -> list of lines."""
        words = s.split(" ")
        lines, cur = [], ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if self.text_width(font, size, trial) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines

# ---------------- palette ----------------
PAPER = (247, 239, 216)
CARD = (255, 252, 240)
INK = (26, 26, 26)
NAVY = (18, 38, 78)
NAVY2 = (30, 58, 110)
RED = (196, 30, 30)
RED_D = (150, 20, 20)
GOLD = (212, 160, 32)
OCHRE = (200, 120, 20)
TEAL = (0, 128, 128)
GREEN = (34, 120, 60)
SKY = (135, 190, 220)
SKY_D = (70, 110, 160)
GREY = (110, 110, 110)
GREY_L = (200, 200, 200)
BORDER = (190, 175, 140)
WHITE = (255, 255, 255)
CREAM_T = (255, 240, 200)

def vgrad(cv, x, y, w, h, c1, c2, n=5):
    """Vertical gradient as n bands (deterministic, stdlib)."""
    for i in range(n):
        t = i / max(1, n - 1)
        c = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        y0 = int(y + h * i / n)
        y1 = int(y + h * (i + 1) / n)
        cv.fill_rect(int(x), y0, int(w), max(1, y1 - y0), c)

def person(cv, x, y, s, shirt, skin=(220, 180, 140), pants=(40, 40, 60)):
    # simple standing figure, s = height in px; (x, y) = feet centre
    cv.fill_circle(int(x), int(y - s + s * 0.12), max(2, int(s * 0.12)), skin)
    cv.fill_rect(int(x - s * 0.14), int(y - s * 0.72), int(s * 0.28), int(s * 0.42), shirt)
    cv.fill_rect(int(x - s * 0.14), int(y - s * 0.30), int(s * 0.11), int(s * 0.30), pants)
    cv.fill_rect(int(x + s * 0.03), int(y - s * 0.30), int(s * 0.11), int(s * 0.30), pants)

def flag_ua(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h // 2, (0, 90, 170))
    cv.fill_rect(x, y + h // 2, w, h - h // 2, (255, 210, 0))

def flame(cv, x, y, s, c=(255, 140, 0)):
    cv.fill_poly([(x, y - s), (x + s * 0.45, y), (x - s * 0.45, y)], c)
    cv.fill_poly([(x, y - s * 0.55), (x + s * 0.25, y), (x - s * 0.25, y)], (255, 210, 0))

def smoke(cv, x, y, s, c=(120, 120, 120)):
    for i, r in enumerate((s * 0.5, s * 0.38, s * 0.3)):
        cv.fill_circle(int(x + (i - 1) * s * 0.3), int(y - i * s * 0.55), int(r), c)

# ---------------- scenes: each draws inside box (x, y, w, h) ----------------

def scene_papua(cv, x, y, w, h):
    vgrad(cv, x, y, w, h, (90, 45, 40), (50, 25, 25), 5)  # dusk sky
    cv.fill_rect(x, y + h * 0.62, w, h * 0.38, (30, 20, 20))
    cv.fill_poly([(x, y + h * 0.62), (x + w * 0.25, y + h * 0.30),
                  (x + w * 0.45, y + h * 0.62)], (45, 25, 25))  # hill
    # second house, left
    cv.fill_rect(x + w * 0.05, y + h * 0.50, w * 0.16, h * 0.12, (70, 35, 28))
    cv.fill_poly([(x + w * 0.03, y + h * 0.50), (x + w * 0.13, y + h * 0.38),
                  (x + w * 0.23, y + h * 0.50)], (50, 25, 20))
    cv.fill_rect(x + w * 0.10, y + h * 0.54, w * 0.05, h * 0.08, (255, 200, 80))
    # burning building
    bx, by, bw, bh = x + w * 0.58, y + h * 0.42, w * 0.30, h * 0.20
    cv.fill_rect(bx, by, bw, bh, (90, 40, 30))
    cv.fill_rect(bx + bw * 0.15, by + bh * 0.25, bw * 0.2, bh * 0.3, (255, 200, 80))
    cv.fill_rect(bx + bw * 0.6, by + bh * 0.25, bw * 0.2, bh * 0.3, (255, 200, 80))
    flame(cv, bx + bw * 0.5, by - 2, h * 0.22)
    smoke(cv, bx + bw * 0.5, by - h * 0.25, h * 0.16)
    # crowd
    for i, sh in enumerate((RED, GOLD, TEAL, WHITE, GREEN)):
        person(cv, x + w * (0.10 + i * 0.09), y + h * 0.98, h * 0.34, sh)
    # Indonesian flag
    cv.fill_rect(x + w * 0.86, y + h * 0.08, 2, h * 0.5, INK)
    cv.fill_rect(x + w * 0.86 + 2, y + h * 0.08, w * 0.09, h * 0.12, RED)
    cv.fill_rect(x + w * 0.86 + 2, y + h * 0.20, w * 0.09, h * 0.12, WHITE)

def scene_kyiv(cv, x, y, w, h):
    vgrad(cv, x, y, w, h, (24, 48, 96), (12, 24, 52), 5)  # night blue
    for sx, sy in ((0.12, 0.15), (0.35, 0.08), (0.6, 0.2), (0.85, 0.1), (0.95, 0.3)):
        cv.fill_circle(int(x + w * sx), int(y + h * sy), 2, WHITE)
    # distant skyline
    for i, bh in enumerate((0.22, 0.30, 0.18, 0.26)):
        cv.fill_rect(int(x + w * (0.04 + i * 0.10)), int(y + h * (0.78 - bh)),
                     int(w * 0.07), int(h * bh), (28, 42, 78))
        cv.fill_rect(int(x + w * (0.06 + i * 0.10)), int(y + h * (0.80 - bh)),
                     2, int(h * 0.04), (255, 210, 90))
    # cathedral domes (small, gold, on a low block)
    cv.fill_rect(x + w * 0.55, y + h * 0.52, w * 0.40, h * 0.48, (40, 55, 95))
    cv.fill_rect(x + w * 0.55, y + h * 0.62, w * 0.08, h * 0.38, (35, 48, 85))
    for dx, dr in ((0.63, 0.030), (0.75, 0.038), (0.87, 0.030)):
        cv.fill_circle(int(x + w * dx), int(y + h * 0.52), max(3, int(h * dr * 2.2)), GOLD)
    cv.fill_rect(x + w * 0.55, y + h * 0.34, w * 0.05, h * 0.18, (40, 55, 95))
    # half-mast flag
    cv.fill_rect(x + w * 0.08, y + h * 0.10, 3, h * 0.75, WHITE)
    flag_ua(cv, x + w * 0.08 + 3, y + h * 0.28, int(w * 0.16), int(h * 0.16))
    # 13 candles
    for i in range(13):
        cxp = x + w * (0.14 + i * 0.032)
        cv.fill_rect(int(cxp), int(y + h * 0.80), 3, int(h * 0.18), (240, 230, 200))
        flame(cv, int(cxp) + 1, int(y + h * 0.80), 6, (255, 180, 40))
    person(cv, x + w * 0.42, y + h * 0.98, h * 0.30, INK)

def scene_sarov(cv, x, y, w, h):
    vgrad(cv, x, y, w, h, (170, 170, 170), (120, 120, 120), 5)
    cv.fill_rect(x, y + h * 0.55, w, h * 0.45, (90, 90, 90))
    # plant blocks
    cv.fill_rect(x + w * 0.06, y + h * 0.35, w * 0.30, h * 0.22, (70, 70, 70))
    cv.fill_rect(x + w * 0.42, y + h * 0.28, w * 0.22, h * 0.29, (60, 60, 60))
    cv.fill_rect(x + w * 0.70, y + h * 0.40, w * 0.24, h * 0.17, (80, 80, 80))
    cv.fill_rect(x + w * 0.44, y + h * 0.05, w * 0.05, h * 0.25, (60, 60, 60))  # chimney
    # blast
    bx, by = x + w * 0.53, y + h * 0.30
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        cv.line(int(bx), int(by), int(bx + math.cos(a) * w * 0.16),
                int(by + math.sin(a) * h * 0.28), 4, (255, 140, 0))
    cv.fill_circle(int(bx), int(by), int(h * 0.16), (255, 180, 40))
    cv.fill_circle(int(bx), int(by), int(h * 0.09), (255, 240, 120))
    smoke(cv, bx + w * 0.12, by - h * 0.10, h * 0.18, (100, 100, 100))
    # fence
    for i in range(9):
        cv.fill_rect(int(x + w * (0.03 + i * 0.11)), int(y + h * 0.78), 2, int(h * 0.20), INK)
    cv.hline(int(x), int(y + h * 0.82), int(w), INK)

def scene_jobs(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (230, 235, 245))
    base = y + h * 0.62
    cv.hline(int(x + w * 0.05), int(base), int(w * 0.9), INK)
    vals = [0.42, 0.55, 0.48, 0.30, -0.22]
    bw = w * 0.13
    for i, v in enumerate(vals):
        bx = x + w * (0.08 + i * 0.17)
        col = RED if v < 0 else NAVY2
        if v >= 0:
            cv.fill_rect(int(bx), int(base - h * v), int(bw), int(h * v), col)
        else:
            cv.fill_rect(int(bx), int(base), int(bw), int(h * -v), col)
    cv.draw_text("sans_b", max(9, int(h * 0.22)), x + w * 0.70, y + h * 0.24, "-6K", RED)

def scene_kospi(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (255, 245, 230))
    pts = [(0.05, 0.25), (0.22, 0.18), (0.38, 0.30), (0.55, 0.22),
           (0.68, 0.45), (0.82, 0.72), (0.95, 0.85)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        cv.line(int(x + w * a), int(y + h * b), int(x + w * c), int(y + h * d), 3, RED)
    for (a, b) in pts:
        cv.fill_circle(int(x + w * a), int(y + h * b), 3, RED)
    cv.draw_text("sans_b", max(9, int(h * 0.24)), x + w * 0.06, y + h * 0.95, "-5.01%", RED)

def scene_bitcoin(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (250, 235, 200))
    cv.fill_circle(int(x + w * 0.30), int(y + h * 0.52), int(h * 0.34), (230, 170, 40))
    cv.ring(int(x + w * 0.30), int(y + h * 0.52), int(h * 0.24), int(h * 0.34), (180, 130, 20))
    cv.draw_text("serif_b", int(h * 0.42), int(x + w * 0.30) - int(h * 0.13),
                 int(y + h * 0.68), "B", (120, 80, 0))
    pts = [(0.55, 0.30), (0.68, 0.45), (0.80, 0.42), (0.93, 0.75)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        cv.line(int(x + w * a), int(y + h * b), int(x + w * c), int(y + h * d), 3, RED)
    cv.draw_text("sans_b", max(9, int(h * 0.22)), x + w * 0.58, y + h * 0.95, "$50K", RED)

def scene_rbi(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (235, 245, 235))
    # bank on the left half: pediment + columns
    bw = w * 0.52
    cv.fill_poly([(x + w * 0.04, y + h * 0.45), (x + w * 0.28, y + h * 0.12),
                  (x + w * 0.52, y + h * 0.45)], NAVY2)
    for i in range(3):
        cv.fill_rect(int(x + w * (0.10 + i * 0.15)), int(y + h * 0.48), int(w * 0.07), int(h * 0.40), NAVY2)
    cv.fill_rect(x + w * 0.02, y + h * 0.88, int(bw), int(h * 0.08), NAVY2)
    cv.draw_text("sans_b", max(10, int(h * 0.30)), x + w * 0.58, y + h * 0.62, "6.00%", RED)

def scene_gaza(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (240, 225, 190))
    cv.fill_rect(x, y + h * 0.60, w, h * 0.40, (200, 180, 130))
    for i, tx in enumerate((0.08, 0.38, 0.68)):
        cv.fill_poly([(x + w * tx, y + h * 0.60), (x + w * (tx + 0.13), y + h * 0.32),
                      (x + w * (tx + 0.26), y + h * 0.60)], (250, 245, 230))
        cv.fill_rect(int(x + w * (tx + 0.11)), int(y + h * 0.30), 2, int(h * 0.12), INK)
    # truck
    cv.fill_rect(int(x + w * 0.55), int(y + h * 0.72), int(w * 0.38), int(h * 0.16), (120, 60, 40))
    cv.fill_circle(int(x + w * 0.62), int(y + h * 0.90), 4, INK)
    cv.fill_circle(int(x + w * 0.86), int(y + h * 0.90), 4, INK)
    cv.draw_text("sans_b", max(9, int(h * 0.22)), x + w * 0.06, y + h * 0.22, "500", NAVY)

def scene_knesset(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (225, 235, 245))
    cv.fill_rect(x + w * 0.15, y + h * 0.40, w * 0.70, h * 0.50, (200, 200, 205))
    cv.fill_circle(int(x + w * 0.50), int(y + h * 0.40), max(4, int(h * 0.20)), (160, 160, 165))
    for i in range(5):
        cv.fill_rect(int(x + w * (0.20 + i * 0.13)), int(y + h * 0.55), int(w * 0.06), int(h * 0.30), (120, 120, 125))
    # 48/120 tally bar
    cv.fill_rect(x + w * 0.08, y + h * 0.12, w * 0.84, h * 0.14, GREY_L)
    cv.fill_rect(x + w * 0.08, y + h * 0.12, int(w * 0.84 * 48 / 120), h * 0.14, NAVY2)
    cv.draw_text("sans_b", max(9, int(h * 0.20)), x + w * 0.10, y + h * 0.26, "48 / 120", NAVY)

def scene_hormuz(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.fill_rect(x, y + h * 0.62, w, h * 0.38, (20, 70, 120))
    for i in range(3):
        cv.hline(int(x + w * 0.05), int(y + h * (0.70 + i * 0.09)), int(w * 0.9), (120, 180, 220))
    # tanker
    cv.fill_rect(int(x + w * 0.08), int(y + h * 0.42), int(w * 0.44), int(h * 0.20), (140, 30, 30))
    cv.fill_rect(int(x + w * 0.16), int(y + h * 0.30), int(w * 0.10), int(h * 0.13), WHITE)
    # mine
    mx, my = int(x + w * 0.68), int(y + h * 0.72)
    cv.fill_circle(mx, my, int(h * 0.11), INK)
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        cv.line(mx, my, int(mx + math.cos(a) * h * 0.18), int(my + math.sin(a) * h * 0.18), 2, INK)
    # US ship
    cv.fill_rect(int(x + w * 0.74), int(y + h * 0.38), int(w * 0.20), int(h * 0.12), GREY)
    cv.fill_rect(int(x + w * 0.80), int(y + h * 0.26), int(w * 0.06), int(h * 0.12), GREY)

def scene_kim(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (255, 210, 150))  # dawn
    cv.fill_circle(int(x + w * 0.80), int(y + h * 0.28), int(h * 0.18), (255, 120, 40))
    cv.fill_rect(x, y + h * 0.70, w, h * 0.30, (120, 90, 60))
    # bridge
    cv.fill_rect(int(x), int(y + h * 0.62), int(w), int(h * 0.06), (80, 60, 40))
    # green train
    cv.fill_rect(int(x + w * 0.06), int(y + h * 0.34), int(w * 0.72), int(h * 0.28), (20, 100, 60))
    for i in range(4):
        cv.fill_rect(int(x + w * (0.10 + i * 0.17)), int(y + h * 0.40), int(w * 0.10), int(h * 0.12), (220, 240, 220))
    cv.fill_circle(int(x + w * 0.14), int(y + h * 0.66), 4, INK)
    cv.fill_circle(int(x + w * 0.68), int(y + h * 0.66), 4, INK)

def scene_yoon(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (235, 235, 240))
    cv.fill_rect(x + w * 0.10, y + h * 0.30, w * 0.55, h * 0.60, (180, 180, 185))
    cv.fill_poly([(x + w * 0.05, y + h * 0.32), (x + w * 0.375, y + h * 0.08),
                  (x + w * 0.70, y + h * 0.32)], (150, 150, 155))
    for i in range(3):
        cv.fill_rect(int(x + w * (0.16 + i * 0.17)), int(y + h * 0.48), int(w * 0.08), int(h * 0.38), (140, 140, 145))
    # gavel
    cv.line(int(x + w * 0.72), int(y + h * 0.30), int(x + w * 0.92), int(y + h * 0.70), 4, (90, 60, 30))
    cv.fill_rect(int(x + w * 0.68), int(y + h * 0.22), int(w * 0.18), int(h * 0.12), (90, 60, 30))
    cv.draw_text("sans_b", max(9, int(h * 0.22)), x + w * 0.70, y + h * 0.95, "23", RED)

def scene_strikes(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (30, 30, 50))  # night
    cv.fill_circle(int(x + w * 0.85), int(y + h * 0.20), int(h * 0.12), (240, 230, 200))
    # refinery towers
    for i, th in enumerate((0.45, 0.60, 0.38)):
        cv.fill_rect(int(x + w * (0.10 + i * 0.24)), int(y + h * (0.90 - th)), int(w * 0.14), int(h * th), (70, 70, 80))
    flame(cv, int(x + w * 0.17), int(y + h * 0.44), int(h * 0.20))
    flame(cv, int(x + w * 0.58), int(y + h * 0.28), int(h * 0.24))
    smoke(cv, int(x + w * 0.58), int(y + h * 0.10), int(h * 0.12), (90, 90, 95))
    # drone
    cv.fill_circle(int(x + w * 0.75), int(y + h * 0.45), 3, WHITE)
    cv.line(int(x + w * 0.70), int(y + h * 0.45), int(x + w * 0.80), int(y + h * 0.45), 2, WHITE)

def scene_football(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (30, 110, 50))  # pitch green
    cv.fill_rect(x, y + h * 0.15, w, h * 0.70, (40, 140, 60))
    cv.fill_circle(int(x + w * 0.50), int(y + h * 0.50), int(h * 0.18), WHITE)
    cv.ring(int(x + w * 0.50), int(y + h * 0.50), int(h * 0.13), int(h * 0.18), (40, 140, 60))
    # ball
    cv.fill_circle(int(x + w * 0.78), int(y + h * 0.30), int(h * 0.13), WHITE)
    cv.fill_circle(int(x + w * 0.78), int(y + h * 0.30), int(h * 0.05), INK)
    # scoreboard
    cv.fill_rect(int(x + w * 0.06), int(y + h * 0.08), int(w * 0.46), int(h * 0.22), INK)
    cv.draw_text("sans_b", max(9, int(h * 0.20)), int(x + w * 0.09), int(y + h * 0.26), "PSG 2-0", WHITE)
    person(cv, x + w * 0.30, y + h * 0.95, h * 0.30, RED)
    person(cv, x + w * 0.45, y + h * 0.95, h * 0.30, (255, 255, 255))

def scene_mercosur(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (225, 235, 245))
    # four flags on poles
    flags = [((0, 140, 200), WHITE, (0, 140, 200)),  # placeholder stripes
             ((255, 255, 255), (0, 120, 200), (255, 255, 255)),
             ((0, 100, 180), WHITE, (200, 30, 30)),
             ((0, 140, 90), WHITE, (0, 140, 90))]
    for i, (c1, c2, c3) in enumerate(flags):
        fx = x + w * (0.08 + i * 0.23)
        cv.fill_rect(int(fx), int(y + h * 0.15), 2, int(h * 0.65), INK)
        cv.fill_rect(int(fx) + 2, int(y + h * 0.15), int(w * 0.16), int(h * 0.12), c1)
        cv.fill_rect(int(fx) + 2, int(y + h * 0.27), int(w * 0.16), int(h * 0.12), c2)
        cv.fill_rect(int(fx) + 2, int(y + h * 0.39), int(w * 0.16), int(h * 0.12), c3)
    # handshake table
    cv.fill_rect(int(x + w * 0.10), int(y + h * 0.82), int(w * 0.80), int(h * 0.06), (120, 80, 40))

# ---------------- world map ----------------
# Rough continent polygons in a 0..1 box; recognisable at small size.
CONTINENTS = [
    # North America
    [(0.01, 0.30), (0.06, 0.12), (0.16, 0.06), (0.27, 0.10), (0.30, 0.20),
     (0.24, 0.28), (0.20, 0.40), (0.14, 0.44), (0.08, 0.40), (0.03, 0.36)],
    # South America
    [(0.23, 0.50), (0.29, 0.47), (0.35, 0.52), (0.34, 0.62), (0.29, 0.78),
     (0.26, 0.70), (0.22, 0.58)],
    # Africa
    [(0.47, 0.40), (0.55, 0.34), (0.62, 0.38), (0.63, 0.48), (0.58, 0.62),
     (0.53, 0.66), (0.49, 0.56), (0.45, 0.48)],
    # Europe
    [(0.47, 0.16), (0.52, 0.10), (0.60, 0.12), (0.62, 0.20), (0.57, 0.26),
     (0.51, 0.28), (0.47, 0.22)],
    # Asia
    [(0.62, 0.08), (0.76, 0.04), (0.92, 0.08), (0.99, 0.16), (0.95, 0.28),
     (0.88, 0.34), (0.80, 0.40), (0.72, 0.34), (0.64, 0.30), (0.60, 0.18)],
    # Australia
    [(0.83, 0.62), (0.91, 0.60), (0.95, 0.66), (0.90, 0.72), (0.84, 0.70)],
]
# pin positions (x, y in 0..1 map box) keyed by story number
PINS = {
    1: (0.80, 0.42),   # Papua
    2: (0.53, 0.24),   # Kyiv
    3: (0.61, 0.13),   # Sarov
    4: (0.12, 0.32),   # USA jobs
    5: (0.84, 0.12),   # Seoul
    6: (0.50, 0.50),   # Bitcoin (global - centre)
    7: (0.72, 0.34),   # India
    8: (0.54, 0.37),   # Gaza
    9: (0.59, 0.31),   # Israel
    10: (0.63, 0.42),  # Hormuz
    11: (0.90, 0.18),  # N. Korea
    12: (0.80, 0.21),  # Yoon Seoul
    13: (0.67, 0.20),  # Dzerzhinsk strikes
    14: (0.49, 0.22),  # Paris football
    15: (0.29, 0.60),  # Mercosur
}

def draw_map(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (185, 220, 235))
    for cont in CONTINENTS:
        pts = [(x + px * w, y + py * h) for (px, py) in cont]
        cv.fill_poly(pts, (222, 205, 160))
    # graticule
    for gx in (0.25, 0.5, 0.75):
        cv.fill_rect(int(x + gx * w), int(y), 1, int(h), (160, 200, 215))
    for gy in (0.33, 0.66):
        cv.fill_rect(int(x), int(y + gy * h), int(w), 1, (160, 200, 215))
    for num, (px, py) in sorted(PINS.items()):
        cxp, cyp = int(x + px * w), int(y + py * h)
        cv.fill_circle(cxp, cyp, 8, RED)
        cv.ring(cxp, cyp, 6, 8, WHITE)
        cv.draw_text("sans_b", 9, cxp - 3, cyp + 3, str(num), WHITE)

# ---------------- story data (all verified 05/12, 2 sources unless noted) ----------------
# checks: heroes + mids verified with 2 sources (30), briefs 1 source each (16) = 46
CHIP_COL = {"CONFIRMED": GREEN, "OFFICIAL": NAVY2, "CLAIM": RED, "REPORTED": OCHRE}

HEROES = [
    dict(num=1, scene=scene_papua, kicker="INDONESIA · UNREST",
         headline="Papua counts 62 dead after hoax sparks riots",
         deck="Police: 54 civilians among the dead; 39 in Wamena; 69 hurt; 11,000 fled. A false report of 18 students killed set it off.",
         source="Reuters · AFP · Xinhua", chip="CONFIRMED"),
    dict(num=2, scene=scene_kyiv, kicker="UKRAINE · WAR",
         headline="Kyiv holds a day of mourning for 13 killed",
         deck="Flags at half-mast, entertainment banned, after Russian strikes on 2-3 Dec hit homes and an Obolon mall. A new strike that evening wounds 4.",
         source="Kyiv City · Reuters", chip="CONFIRMED"),
    dict(num=3, scene=scene_sarov, kicker="RUSSIA · BLAST",
         headline="Blast kills 5 at Russia's nuclear arms centre",
         deck="Powder charge detonates at Sarov; the centre says no radiation and no threat to the public. The IAEA notes the report.",
         source="AP · Reuters", chip="CONFIRMED"),
]

MIDS = [
    dict(num=4, scene=scene_jobs, kicker="UNITED STATES · JOBS",
         headline="US payrolls shrink by 6,000",
         deck="Forecast was +90,000; jobless rate 4.0%.",
         source="BLS · Reuters", chip="OFFICIAL"),
    dict(num=5, scene=scene_kospi, kicker="S. KOREA · MARKETS",
         headline="Kospi soars, then tumbles 5%",
         deck="Peak +2.98%, close -5.01% at 5,241.55.",
         source="Yonhap · Korea JoongAng", chip="CONFIRMED"),
    dict(num=6, scene=scene_bitcoin, kicker="GLOBAL · MARKETS",
         headline="Bitcoin breaks below $50,000",
         deck="Falls to $49,087, down 7% on the day.",
         source="CoinMetrics · Glassnode", chip="CONFIRMED"),
    dict(num=7, scene=scene_rbi, kicker="INDIA · ECONOMY",
         headline="India surprises with a half-point hike",
         deck="Repo to 6.00% in a 5-1 vote; inflation over 6%.",
         source="RBI · Reuters", chip="OFFICIAL"),
    dict(num=8, scene=scene_gaza, kicker="GAZA · PEACE FORCE",
         headline="Gaza force 'in 30 to 60 days'",
         deck="500 troops in 30-60 days; base in Rafah.",
         source="AP · Al Jazeera", chip="CONFIRMED"),
    dict(num=9, scene=scene_knesset, kicker="ISRAEL · POLITICS",
         headline="Eisenkot vows a new government next week",
         deck="Rejects Netanyahu offer; due Sun.",
         source="AP · Xinhua", chip="CONFIRMED"),
    dict(num=10, scene=scene_hormuz, kicker="IRAN · STRAIT OF HORMUZ",
         headline="Iran says more tankers hit sea mines",
         deck="US destroyed 2 drone boats; no ship named.",
         source="CENTCOM · Al Jazeera", chip="CLAIM"),
    dict(num=11, scene=scene_kim, kicker="N. KOREA · CHINA",
         headline="Kim back home by train at dawn",
         deck="Ends first state visit to China.",
         source="KCNA · Reuters", chip="OFFICIAL"),
    dict(num=12, scene=scene_yoon, kicker="S. KOREA · COURTS",
         headline="Yoon's drone-case term cut to 23 years",
         deck="Court cuts 30 years to 23; Kim also 23, Yeo 10.",
         source="Reuters · Yonhap", chip="OFFICIAL"),
    dict(num=13, scene=scene_strikes, kicker="UKRAINE · WAR",
         headline="Ukraine hits back deep inside Russia",
         deck="Dzerzhinsk plant, Temryuk port, Taneco hit.",
         source="General Staff", chip="REPORTED"),
    dict(num=14, scene=scene_football, kicker="FRANCE · ITALY · SPORT",
         headline="PSG win 10th in a row; Roma's run ends",
         deck="PSG 2-0 Toulouse; Bologna 1-0 Roma.",
         source="AP", chip="CONFIRMED"),
    dict(num=15, scene=scene_mercosur, kicker="URUGUAY · MERCOSUR",
         headline="Mercosur summit in Montevideo",
         deck="Presidency to Argentina; no quota deal.",
         source="Bloomberg", chip="CONFIRMED"),
]

BRIEFS = [
    ("EU JUSTICE", "Children's rights agreed; firearms-trafficking position set — Brussels"),
    ("PHILIPPINES", "Sara Duterte takes the stand at her impeachment trial"),
    ("SAUDI ARABIA", "Saudis down Houthi missile over Riyadh, 2nd night running"),
    ("ITALY", "24-hour general strike stops trains; flights hit"),
    ("AUSTRALIA", "Sydney's first big heatwave — 41.7°C at the airport"),
    ("USA", "John Bolton faces sentencing in Maryland"),
    ("AUSTRALIA", "Court: Woolworths discounts misled shoppers"),
    ("THE HAGUE", "Duterte trial day 5; ex-rapporteur testifies"),
    ("USA", "Rubio to see UK, French and German aides"),
    ("USA", "Trump diesel deal dead — tanker turns back to Europe"),
    ("UK", "FTSE 100 closes at a record"),
    ("JAPAN", "Nikkei falls 2.70%, below 60,000"),
    ("GERMANY", "Bayern 1-0 Paderborn, back on top"),
    ("SPAIN", "Alaves 2-2 Espanyol"),
    ("MOZAMBIQUE", "COSAFA U-17 cup opens in Maputo"),
    ("INDIA", "Sensex up 0.52% as the RBI hikes"),
]

NUMBERS = [
    ("62", "dead in Papua unrest"),
    ("13", "civilians mourned in Kyiv"),
    ("5", "dead in Sarov blast"),
    ("-6,000", "US jobs lost in Nov"),
    ("-5.01%", "Kospi falls"),
    ("500", "troops for Gaza in 60 days"),
]

UTC_TIMES = [
    ("04:50", "Papua count"),
    ("05:43", "Kospi halt"),
    ("06:01", "Sarov disclosure"),
    ("06:30", "Kospi close"),
    ("13:30", "US jobs"),
    ("19:45", "PSG kick-off"),
]

DATE_CHECK = [
    "Buffett dies, 96 (1 Dec)", "Caine dies, 93 (2 Dec)",
    "Mexico quake M6.8, 7 hurt (30 Nov)", "California storm kills 3 (2 Dec)",
    "Houthi strike kills 4 Syrian officers (3 Dec)", "Nepal declares 3,915 flood dead (3 Dec)",
    "Huang: chips smuggled to China (3 Dec)", "Trump signs permitting overhaul (3 Dec)",
]
STILL_TO_COME = "Gambia votes Sat 5 Dec · N. Cyprus votes Sun 6 Dec · Eisenkot deadline Sun 6 Dec"

PIN_LEGEND = ["1 Papua", "2 Kyiv", "3 Sarov", "4 US jobs", "5 Kospi", "6 Bitcoin",
              "7 India", "8 Gaza", "9 Israel", "10 Hormuz", "11 N. Korea",
              "12 Yoon", "13 Russia", "14 Paris", "15 Mercosur"]

# ---------------- layout ----------------
W, H = 1024, 1024
MX = 14

def chip(cv, x, y, label):
    col = CHIP_COL[label]
    w = int(cv.text_width("sans_b", 9.5, label)) + 10
    cv.fill_rect(x, y, w, 13, col)
    cv.draw_text("sans_b", 9.5, x + 5, y + 10, label, WHITE)
    return w

def card(cv, x, y, w, h, st, hero=False):
    cv.fill_rect(x, y, w, h, CARD)
    cv.fill_rect(x, y, w, 1, BORDER)
    cv.fill_rect(x, y + h - 1, w, 1, BORDER)
    cv.fill_rect(x, y, 1, h, BORDER)
    cv.fill_rect(x + w - 1, y, 1, h, BORDER)
    scene_h = 80 if hero else 40
    st["scene"](cv, x + 1, y + 1, w - 2, scene_h)
    # number badge
    n = str(st["num"])
    bx, by = x + 8, y + 8
    cv.fill_circle(bx + 8, by + 8, 9, RED)
    cv.ring(bx + 8, by + 8, 7, 9, WHITE)
    cv.draw_text("sans_b", 11, bx + 8 - (3 if len(n) == 1 else 6), by + 12, n, WHITE)
    ksize, hsize, dsize = (10, 17, 10.5) if hero else (9.5, 11.5, 9.5)
    if hero:
        cv.draw_text("sans_b", ksize, x + 8, y + scene_h + 14, st["kicker"], RED)
        lines = cv.wrap("serif_b", hsize, st["headline"], w - 16)
        assert len(lines) <= 2, ("headline too long", st["num"], lines)
        ty = y + scene_h + 20
        for ln in lines:
            ty += hsize + 2
            cv.draw_text("serif_b", hsize, x + 8, ty, ln, INK)
        ty += 4
        for ln in cv.wrap("sans", dsize, st["deck"], w - 16)[:3]:
            ty += dsize + 2
            cv.draw_text("sans", dsize, x + 8, ty, ln, (60, 60, 60))
    else:
        cv.draw_text("sans_b", ksize, x + 8, y + scene_h + 12, st["kicker"], RED)
        lines = cv.wrap("serif_b", hsize, st["headline"], w - 16)
        assert len(lines) <= 2, ("headline too long", st["num"], lines)
        ty = y + scene_h + 18
        for ln in lines:
            ty += hsize + 2
            cv.draw_text("serif_b", hsize, x + 8, ty, ln, INK)
        dlines = cv.wrap("sans", dsize, st["deck"], w - 16)
        assert len(dlines) <= 1, ("mid deck too long", st["num"], dlines)
        ty += dsize + 3
        cv.draw_text("sans", dsize, x + 8, ty, dlines[0], (60, 60, 60))
    # source + chip at card bottom
    sy = y + h - 15
    cv.draw_text("sans", 9, x + 8, sy + 9, st["source"], GREY)
    chip(cv, x + w - 8 - (int(cv.text_width("sans_b", 9.5, st["chip"])) + 10), sy - 1, st["chip"])
    return

def build():
    cv = Canvas(W, H, PAPER)
    # ---- masthead block (navy) ----
    cv.fill_rect(0, 0, W, 108, NAVY)
    cv.draw_text("sans_b", 13, MX, 22, "THE WORLD IN ONE DAY", GOLD)
    right = "31 STORIES · 11 REGIONS · 6 CONTINENTS · 46 CHECKS PASS"
    cv.draw_text("sans", 11, W - MX - cv.text_width("sans", 11, right), 22, right, WHITE)
    cv.fill_rect(MX, 30, W - 2 * MX, 1, (90, 110, 160))
    cv.draw_text("serif_b", 46, MX, 76, "FRIDAY 4 DECEMBER 2026", WHITE)
    cv.draw_text("sans", 13, MX, 100,
                 "Papua counts 62 dead · Kyiv mourns 13 · Sarov blast kills 5 — each dated 4 Dec",
                 (255, 220, 120))
    # ---- numbers strip ----
    ny, nh = 112, 54
    cellw = (W - 2 * MX - 5 * 6) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MX + i * (cellw + 6)
        cv.fill_rect(int(cx), ny, int(cellw), nh, CARD)
        cv.fill_rect(int(cx), ny, int(cellw), 1, BORDER)
        cv.fill_rect(int(cx), ny + nh - 1, int(cellw), 1, BORDER)
        cv.draw_text("serif_b", 26, int(cx) + 10, ny + 32, num, RED if i != 3 else NAVY)
        lw = cv.text_width("sans", 10, lab)
        cv.draw_text("sans", 10, int(cx) + 10, ny + 48, lab, (70, 70, 70))
    # ---- UTC strip ----
    uy = 172
    cv.draw_text("sans_b", 11, MX, uy + 10, "UTC", NAVY)
    ux = MX + 34
    for t, lab in UTC_TIMES:
        cv.draw_text("sans_b", 11, int(ux), uy + 10, t, RED)
        ux += cv.text_width("sans_b", 11, t) + 6
        cv.draw_text("sans", 11, int(ux), uy + 10, lab, INK)
        ux += cv.text_width("sans", 11, lab) + 22
    # ---- heroes ----
    heroes = list(HEROES)
    if os.environ.get("VARIANT") == "kyiv":
        heroes = [heroes[1], heroes[0], heroes[2]]
    hy, hh = 190, 192
    hw = (W - 2 * MX - 2 * 12) / 3
    for i, st in enumerate(heroes):
        card(cv, int(MX + i * (hw + 12)), hy, int(hw), hh, st, hero=True)
    # ---- map row ----
    my, mh = 392, 120
    draw_map(cv, MX, my, 340, mh)
    cv.draw_text("sans_b", 10, MX + 350, my + 12, "WHERE IT HAPPENED", RED)
    for i, leg in enumerate(PIN_LEGEND):
        col = i // 8
        row = i % 8
        cv.draw_text("sans", 10, MX + 350 + col * 78, my + 26 + row * 12, leg, INK)
    # contradiction panel
    px, pw = 508, 248
    cv.fill_rect(px, my, pw, mh, CARD)
    cv.fill_rect(px, my, pw, 1, BORDER)
    cv.fill_rect(px, my + mh - 1, pw, 1, BORDER)
    cv.draw_text("sans_b", 11, px + 8, my + 14, "CLAIMED vs REAL", RED)
    contra = ("CLAIMED: 4 Syrian officers died in a training accident — Riyadh, Damascus. "
              "REAL: a Houthi strike, officials tell AP and Reuters. "
              "OUR CALL: REPORTED — both accounts printed; neither side confirmed.")
    ty = my + 30
    for ln in cv.wrap("sans", 10.5, contra, pw - 16):
        cv.draw_text("sans", 10.5, px + 8, ty + 10, ln, INK)
        ty += 13.5
    # traps panel
    tx, tw = 764, W - MX - 764
    cv.fill_rect(tx, my, tw, mh, NAVY)
    cv.draw_text("sans_b", 11, tx + 8, my + 14, "TRAPS CAUGHT", GOLD)
    traps = ("1. '18 students killed in Kendari' — HOAX, police confirm; the rumour set off "
             "riots that killed 62. 2. 'Kospi crash ends the AI boom' — Kospi still +6.63% "
             "on the week.")
    ty = my + 30
    for ln in cv.wrap("sans", 10.5, traps, tw - 16):
        cv.draw_text("sans", 10.5, tx + 8, ty + 10, ln, WHITE)
        ty += 13.5
    # ---- mid cards ----
    midw = (W - 2 * MX - 3 * 8) / 4
    midh = 108
    for r in range(3):
        for c in range(4):
            st = MIDS[r * 4 + c]
            card(cv, int(MX + c * (midw + 8)), 520 + r * (midh + 7), int(midw), midh, st)
    # ---- briefs ----
    by = 862
    cv.draw_text("sans_b", 11, MX, by + 11, "ALSO ON FRIDAY 4 DECEMBER — 16 MORE", RED)
    for i, (tag, txt) in enumerate(BRIEFS):
        col = i // 8
        row = i % 8
        bx = MX + col * 508
        byy = by + 26 + row * 9.5
        cv.draw_text("sans_b", 9.5, int(bx), int(byy) + 9, tag + ": ", RED)
        twd = cv.text_width("sans_b", 9.5, tag + ": ")
        cv.draw_text("sans", 9.5, int(bx + twd), int(byy) + 9, txt, INK)
    # ---- DATE CHECK ----
    dy = 966
    cv.fill_rect(0, dy, W, 46, NAVY)
    cv.draw_text("sans_b", 11, MX, dy + 13, "DATE CHECK — NOT 4 DECEMBER, SO LEFT OUT:", GOLD)
    lines = []
    cur = ""
    for item in DATE_CHECK:
        trial = (cur + " · " + item).strip(" ·")
        if cv.text_width("sans", 10, trial) <= W - 2 * MX or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = item
    if cur:
        lines.append(cur)
    lines.append("STILL TO COME: " + STILL_TO_COME)
    for i, ln in enumerate(lines[:3]):
        cv.draw_text("sans", 10, MX, dy + 23 + i * 10, ln, WHITE)
    # ---- footer ----
    cv.draw_text("sans", 8.5, MX, 1021,
                 "CONFIRMED 2+ outlets · OFFICIAL government or court record · CLAIM one side, unverified · "
                 "TODAY scheduled for 4 Dec · drawings are illustrations, not photos", GREY)
    return cv

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    cv = build()
    n = write_png(os.path.join(out, "entry.png"), W, H, cv.buf)
    print("wrote entry.png", n, "bytes")
    assert n <= 1048576, "over 1 MiB"

if __name__ == "__main__":
    main()
