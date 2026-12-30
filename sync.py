"""Export only known public game IDs and playtime. No account credentials."""
from pathlib import Path
import json,re,sys,os,urllib.request
ids=['570','1281930','105600','284160','242760','4000','1091500']
def public():
 import subprocess
 text=subprocess.check_output(['curl','--fail','--silent','--show-error','--location','--max-time','25','https://steamcommunity.com/profiles/76561199721582563/?l=english'],text=True)
 return parse(text)
def parse(text):
 out={}
 for box in text.split('class="recent_game"')[1:]:
  app=re.search(r'steamcommunity.com/app/(\d+)',box)
  hours=re.search(r'([\d,.]+) hrs? on record',box)
  if app and hours and app[1] in ids:out[app[1]]=round(float(hours[1].replace(',','')))
 if not out and 'recent_game_content' not in text:raise ValueError('Steam recent games unavailable')
 return out
def write(path,data):
 if not path.parent.is_dir():return
 if path.is_symlink():raise ValueError('Refusing link')
 if path.exists() and path.read_text()==data:return
 import tempfile
 with tempfile.NamedTemporaryFile(dir=path.parent,mode='w',delete=False) as f:f.write(data)
 os.replace(f.name,path)
if __name__=='__main__':
 if sys.argv[1]=='public':
  dest=Path('steam.json')
  current=json.loads(dest.read_text())
  current.update(public())
  write(dest,json.dumps(current,sort_keys=True)+'\n')
