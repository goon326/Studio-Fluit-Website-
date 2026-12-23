import base64
s=open('src.html').read().replace('/*FONTS*/',open('fonts.css').read())
for k in ['BALL','ELAINE','SPILL','MULTI','GORI']:
    s=s.replace(f'/*IMG_{k}*/','data:image/jpeg;base64,'+base64.b64encode(open(f'img/{k.lower()}.jpg','rb').read()).decode())
assert '/*IMG_' not in s
open('../site/index.html','w').write(s)
open('../site/404.html','w').write(open('404.html').read().replace('/*FONTS*/',open('fonts.css').read()))
