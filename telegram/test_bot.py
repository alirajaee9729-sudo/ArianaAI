import bot,sqlite3
bot.db=sqlite3.connect(':memory:')
bot.db.execute('create table history(ts text,action text,result text)')
for uid,kind,ok in [(10,'private',True),(12,'private',False),(10,'group',False)]:
    assert bot.allowed({'from':{'id':uid},'chat':{'id':uid,'type':kind}},10)==ok
assert bot.handle('restart cis1')==bot.HELP
assert bot.handle('وضعیت unknown')==bot.HELP
bot.handle('/review')
code=bot.pending[0]
bot.handle('/confirm '+code)
assert 'pending_admin' in bot.handle('/history')
assert 'نامعتبر' in bot.handle('/confirm '+code)
for q in ['/status','وضعیت cis1','روتر l2tp','شبکه gateway']:
    print(bot.handle(q).splitlines()[:2])
print('TESTS_OK')
