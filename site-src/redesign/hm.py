import re,sys;sys.argv=['x']
import loc,shell
t=open('home.html').read();b,css=loc.conv(t)
open('loc/home.html','w').write(f'<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>{loc.CORE}{css}</style><body class="home page page-id-21">{loc.FIX(shell.HEADER)}{loc.FIX(b)}{shell.FOOTER}')
from tk import *
with tab('home') as g:
    g.wait_for_timeout(800);print(g.evaluate('document.documentElement.scrollHeight'))
    y=g.evaluate("document.querySelector('#set').getBoundingClientRect().top+scrollY");g.evaluate(f'window.scrollTo(0,{y}-80)');g.wait_for_timeout(600);g.screenshot(path='o/hm1.png',full_page=False)
    g.evaluate("window.scrollBy(0,820)");g.wait_for_timeout(500);g.screenshot(path='o/hm2.png')
