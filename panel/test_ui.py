from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/opt/ariana-ui-test/chrome',args=['--disable-gpu','--disable-dev-shm-usage'])
 for width in [390,1440]:
  p=b.new_page(viewport=dict(width=width,height=844),is_mobile=width==390,has_touch=width==390)
  errors=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.goto('https://ai.erfan-rajaee.ir/')
  p.fill('#user','ariana')
  p.fill('#pw',Path('/etc/ariana-credentials/panel-initial').read_text().strip())
  p.click('form button')
  p.wait_for_selector('aside',timeout=8000)
  for i in range(13):
   p.locator('aside button').nth(i).click(timeout=3000)
   assert p.locator('section h2').inner_text()==p.locator('aside button').nth(i).inner_text()
   if p.evaluate('document.documentElement.scrollWidth>innerWidth'): print('overflow',width,i)
  print('UI',width,'13 pages',errors,flush=True)
  p.close()
 b.close()