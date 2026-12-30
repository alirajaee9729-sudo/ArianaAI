from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/opt/ariana-ui-test/chrome',args=['--disable-gpu','--disable-dev-shm-usage'])
 for width in [390,1440]:
  p=b.new_page(viewport=dict(width=width,height=844),is_mobile=width==390,has_touch=width==390)
  p.goto('https://ai.erfan-rajaee.ir/')
  p.fill('#user','ariana')
  p.fill('#pw',Path('/etc/ariana-credentials/panel-initial').read_text().strip())
  p.click('form button')
  p.locator('aside button').nth(8).click(timeout=10000)
  a=p.locator('section article').first.inner_text()
  assert ('ariana-phase9-test' in a)==(sys.argv[1]=='active')
  hist=p.locator('section article').last.inner_text()
  assert 'ariana-phase9-test' in hist
  if sys.argv[1]=='closed': assert 'بازیابی' in hist
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.locator('aside button').nth(11).click()
  assert 'گزارش آریانا' in p.locator('section').inner_text()
  print(width,sys.argv[1],'PASS')
  p.close()
 b.close()
