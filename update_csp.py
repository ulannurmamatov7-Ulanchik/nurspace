"""Пересчитать хеш встроенного скрипта в _headers после правки index.html.
Запуск: python3 update_csp.py"""
import re, hashlib, base64
s = open('index.html', encoding='utf-8').read()
hs = ["'sha256-" + base64.b64encode(hashlib.sha256(x.encode()).digest()).decode() + "'"
      for x in re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', s, re.S)]
h = open('_headers', encoding='utf-8').read()
h = re.sub(r"script-src 'self' (?:'sha256-[^']+' )+", "script-src 'self' " + ' '.join(hs) + ' ', h)
open('_headers', 'w', encoding='utf-8').write(h)
print('CSP обновлен:', ', '.join(hs))
