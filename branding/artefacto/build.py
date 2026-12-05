import json
P=json.load(open('../paths.json'))
L,Bm=P['logo'],P['B']
LOGO=f'<svg viewBox="0 0 {L["w"]} {L["h"]}" role="img" aria-label="Bela Beauty Studio"><path fill="currentColor" fill-rule="evenodd" d="{L["d"]}"/></svg>'
BSVG=f'<svg viewBox="0 0 {Bm["w"]} {Bm["h"]}" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{Bm["d"]}"/></svg>'
html=open('page.html').read().replace('{{LOGO}}',LOGO).replace('{{B}}',BSVG)
open('index.html','w').write(html)
