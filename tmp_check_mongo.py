import lovely, json

mem = lovely._mongo_load('memoria', {'IM': {}})
inc = lovely._mongo_load('inconsciente', {'INCO': {}})
print('mongo enabled', lovely._mongo_enabled)
print('mem keys', list(mem.keys())[:10])
print('inc keys', list(inc.keys())[:10])
print('mem IM len', len(mem.get('IM', {})))
print('inc INCO len', len(inc.get('INCO', {})))
print('mem sample', json.dumps(mem, ensure_ascii=False, indent=2)[:800])
