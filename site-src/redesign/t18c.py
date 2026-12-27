from tk import *
with tab('permit-shot-clock-laws') as g:
    T=lambda i:g.inner_text(i)
    for s in('FL','TN','AZ','TX','MN'):
        if not g.locator(f'button.st[data-s={s}]').count():print(s,'none');continue
        g.click(f'button.st[data-s={s}]');print(s,'|',g.input_value('#tkA'),'|',T('#tkD'),'|',T('#tkE')[:120],'|',T('#tkH')[:120])
        if s=='AZ':g.click('#tkX');print('   copy says:',T('#tkM'));g.click('#tkI');print('   cal says:',T('#tkM'));g.fill('#tkA','45');g.fill('#tkPn','B-22');print('  ',T('#tkD'));g.click('#tkX');g.wait_for_timeout(80);print('  ',g.clip())
