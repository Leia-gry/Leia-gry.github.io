# Elfik wg rysunku Lei (jednostki = obraz/10; tekstura 2x)
OL='#0b3d28'; GR='url(#eg)'; WH='url(#ew)'; WS='#b9c2d0'; SK='url(#es)'; SKS='#c87048'
defs=('<defs><linearGradient id="eg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0f5c3c"/><stop offset=".45" stop-color="#167a55"/><stop offset="1" stop-color="#0a4a30"/></linearGradient>'
 '<linearGradient id="ew" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe3ec"/></linearGradient>'
 '<radialGradient id="es" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#f9c4a0"/><stop offset="1" stop-color="#e8946a"/></radialGradient>'
 '<radialGradient id="eh" cx=".5" cy=".2" r=".9"><stop offset="0" stop-color="#8a3a1c"/><stop offset="1" stop-color="#4a1a0c"/></radialGradient></defs>')
def p(d,f,sw=0.7,st=OL,ex=''): return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" %s/>'%(d,f,st,sw,ex)
body=defs
# nogi
body+=p("M 56 177 L 58 218 Q 57 226 49 231 Q 46 236 53 236.5 Q 67 234 69 222 L 69.5 178 Z",GR)
body+=p("M 73 178 L 74 222 Q 76 234 90 236.5 Q 97 236 93 231 Q 85 226 85 218 L 86.5 177 Z",GR)
# lewa ręka (statyczna) + rękawiczka
body+=p("M 50 121 Q 44 133 40 146 L 31 170 L 40.5 173 L 51 151 Z",GR)
body+=p("M 30.5 169.5 L 41 173 Q 39 177 41 181 Q 43 184 41 186 Q 38 188 36 187 Q 31 192 26 190 Q 21 187 24 180 Q 27 174 30.5 169.5 Z",WH,0.7,WS)
# tułów
body+=p("M 51 119 Q 50 150 52 174 Q 55 178 71 178.5 Q 86 178 89 174 Q 91.5 150 91 119 Z",GR,0.8)
body+='<path d="M 55 121 Q 54.5 150 55.5 171 M 87 121 Q 87.5 150 86.5 171" fill="none" stroke="#1e8a60" stroke-width="0.5" stroke-dasharray="1.6 1.4"/>'
# kołnierz
body+=p("M 57.5 98 L 41 121 L 59 119.5 L 71 132 L 83 119.5 L 100.5 121 L 84.5 98 Q 71 103.5 57.5 98 Z",WH,0.7,WS)
body+='<path d="M 59 99.5 Q 71 104 83 99.5" fill="none" stroke="%s" stroke-width="0.6"/>'%WS
# uszy
ear="M 48.5 67 Q 40 59 35 58.5 Q 32 60 33 66 Q 35 77 41 82 Q 45 85 48 85.5 Z"
body+=p(ear,SK,0.7,SKS)+'<path d="M 46 72 Q 40 65 37 64 Q 36 70 39 76 Q 42 79 45.5 79.5" fill="none" stroke="%s" stroke-width="0.5"/>'%SKS
earR="M 93.5 67 Q 102 59 107 58.5 Q 110 60 109 66 Q 107 77 101 82 Q 97 85 94 85.5 Z"
body+=p(earR,SK,0.7,SKS)+'<path d="M 96 72 Q 102 65 105 64 Q 106 70 103 76 Q 100 79 96.5 79.5" fill="none" stroke="%s" stroke-width="0.5"/>'%SKS
# twarz
body+=p("M 49 62 Q 47.5 74 47 86 Q 50 99 71 99.5 Q 92 99 95 86 Q 94.5 74 93 62 Z",SK,0.7,SKS)
body+='<ellipse cx="54.5" cy="85" rx="5.5" ry="3.5" fill="#f08070" opacity=".45"/><ellipse cx="87.5" cy="85" rx="5.5" ry="3.5" fill="#f08070" opacity=".45"/>'
# włosy
body+=p("M 47.5 60 Q 71 51 94.5 60 L 93 67.5 Q 91 69 89.5 66 L 88 61 Q 85 64 81 61.5 Q 77 64.5 73 62 Q 69 65 65 62 Q 61 64.5 57 61.5 Q 54 64 53 61 L 51.5 66 Q 50 69 48.5 67 Z",'url(#eh)',0.6,'#3a1408')
# oczy
for cx,d in ((62.5,-1),(79.5,1)):
    body+='<ellipse cx="%s" cy="75.5" rx="4.1" ry="5.2" fill="#ffffff" stroke="#3a1a10" stroke-width="0.5"/><circle cx="%s" cy="76.3" r="3.3" fill="#2a78c8"/><circle cx="%s" cy="76.3" r="2" fill="#111"/><circle cx="%s" cy="74.4" r="0.95" fill="#fff"/><circle cx="%s" cy="77.6" r="0.4" fill="#fff"/>'%(cx,cx,cx,cx-1,cx+1)
    body+='<path d="M %s 67 Q %s 65 %s 67" fill="none" stroke="#3a1a10" stroke-width="0.55" stroke-linecap="round"/>'%(cx-4.5,cx,cx+4.5)
    body+='<path d="M %s 70.5 l %s -3.5 M %s 69 l %s -3 M %s 68.6 l %s -2.8" stroke="#3a1a10" stroke-width="0.45" stroke-linecap="round"/>'%(cx+d*3.6,d*2.6,cx+d*1.6,d*1.2,cx-d*0.4,d*0.3)
# nos, usta
body+='<ellipse cx="71" cy="81" rx="1.1" ry="0.7" fill="#f8d0b8"/><path d="M 68.5 82 Q 71 85 73.5 82" fill="none" stroke="%s" stroke-width="0.5"/>'%SKS
body+='<path d="M 63 88.5 Q 71 93 79 88.5" fill="none" stroke="%s" stroke-width="0.6" stroke-linecap="round"/><path d="M 67.5 90.5 Q 71 95 74.5 90.5 Q 71 91.5 67.5 90.5 Z" fill="#d83a22" stroke="#a82818" stroke-width="0.35"/>'%SKS
body+='<path d="M 63 87 Q 61.8 88.6 63.4 89.6 M 79 87 Q 80.2 88.6 78.6 89.6" fill="none" stroke="%s" stroke-width="0.45"/>'%SKS
# czapka
body+=p("M 45 54.5 C 46.5 36, 57 20, 70.5 7.5 C 74.5 5.5, 79 9, 82 14.5 C 89 29, 94 42, 97.5 54.5 Z",GR,0.7)
body+='<circle cx="72.3" cy="7" r="5.3" fill="url(#ew)" stroke="%s" stroke-width="0.6"/>'%WS
body+=p("M 43 58.5 Q 70 41 99 56 Q 101.5 60 97.5 62 Q 95 62.5 93.5 61 Q 70 49 46 61 Q 43.5 62 42.5 60.5 Z",WH,0.7,WS)
# pompon przed czapką
body='<g transform="scale(2)">'+body+'</g>'
arm=('<g transform="scale(2)"><path d="M 5 3 Q 11 16 14 32 L 18 53.5 L 8 54.5 L 5 32 Z" fill="url(#ag)" stroke="%s" stroke-width="0.7" stroke-linejoin="round"/>'%OL+
     '<path d="M 7 54 L 18.2 53 Q 20 62 18.5 68 Q 15.5 72.5 11.5 71.5 Q 9 70.5 8.2 66.5 Q 5.2 65.5 5 61.5 Q 5 57 7 54 Z" fill="url(#aw)" stroke="%s" stroke-width="0.7" stroke-linejoin="round"/></g>'%WS)
arm=('<defs><linearGradient id="ag" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#167a55"/><stop offset="1" stop-color="#0a4a30"/></linearGradient><linearGradient id="aw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe3ec"/></linearGradient></defs>')+arm
open('/home/claude/build/elf2_body.svg','w').write(body); open('/home/claude/build/elf2_arm.svg','w').write(arm)
