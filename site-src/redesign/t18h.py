from tk import *
with tab('readiness-check') as g:
    f=g.frame_locator('#ready');T=lambda s:f.locator(s).inner_text()
    print(T('.card')[:230]);f.locator('[data-k=l]').click();f.locator('[data-s="0"]').click()
    for i in range(5):
        print(i,T('#h'));f.locator('[data-v="2"]').click()
    g.go();g.wait_for_timeout(400);print(T('.why'));f.locator('#res').click();print('resumed at:',T('#h'))
    for i in range(7):f.locator(f'[data-v="{1 if i%2 else 3}"]').click()
    print(T('.card')[:330]);f.locator('#a').click();print([x for x in T('.card').split('\n') if 'Last time' in x])
    f.locator('[data-s="0"]').click()
    for i in range(12):f.locator('[data-v="3"]').click()
    print(T('.card')[:240]);f.locator('#a').click();f.locator('[data-s="2"]').click()
    f.locator('#hm').click();print('home again',T('#h'))
