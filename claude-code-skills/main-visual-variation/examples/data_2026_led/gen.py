# 데이터 진흥주간 인사말씀: 장관 발표 모습 생성(개인 GPT, codex exec). variation.py 와 같은 방식 + 세로/가로 크기 유지.
import re, shutil, subprocess, sys, json
from pathlib import Path
def model():
    try:
        d=json.loads((Path.home()/".codex"/"models_cache.json").read_text(encoding="utf-8")); ms=d.get("models",d) if isinstance(d,dict) else d
        return min(ms,key=lambda m:int(m.get("priority",99)))["slug"]
    except Exception: return "gpt-6.1-sol"
kind, out = sys.argv[1], Path(sys.argv[2]).resolve()
FACE=("The attached images show the same Korean man (glasses with thin round dark frames, short dark side-parted hair, navy suit). "
      "Keep his face, glasses, hairstyle, age and build exactly the same - he must be clearly recognizable as this person. ")
P={"half":FACE+("Create a realistic professional event photograph, landscape 16:9, of him giving a welcome speech at a conference: "
   "waist-up framing, standing behind a modern dark lectern with a slim gooseneck microphone, mouth slightly open mid-sentence, natural confident expression, "
   "one hand making a light open gesture at chest height, navy suit, white shirt, dark navy tie, small lapel pin. Looking slightly to the side of the camera as if addressing the audience. "
   "Plain smooth blue studio background (#1f5fbf to #2a7ad8 gradient), soft key light from front-left, clean skin tone, sharp focus. "
   "No text, no logos, no name tag, no watermark. Save as PNG to: {OUT}"),
 "slim":("Images 1-3 show the same Korean man (thin round dark glasses, short dark side-parted hair). Keep his face, glasses, hair, age and build exactly the same - clearly recognizable. "
   "Create a realistic full-body photo, portrait 9:16, shot from far away with an 85mm telephoto lens, camera at waist height, no wide-angle distortion, natural realistic adult male body proportions (about 7.5 heads tall, normal leg length, normal-sized feet), of him giving a welcome speech standing directly behind a slim modern event lectern: "
   "the lectern is a wide shallow rectangular top box (front face matte light grey, about 70 cm wide and 15 cm tall) with a cream-beige slanted underside, mounted on ONE slim white rectangular column (about 8 cm wide) that stands on a round flat white base disc on the floor; "
   "a black gooseneck microphone rises from the top toward his mouth. Because the column is slim, his whole body is visible behind it: navy two-button suit, white shirt, dark navy tie, both trouser legs straight down, black dress shoes standing on the floor just behind the base disc, feet shoulder-width apart, centered on the column. "
   "Both hands raised just above the lectern top making open explaining gestures, mouth slightly open mid-sentence, looking at the audience (camera). "
   "Pure white seamless background (#ffffff), even soft light, no floor line, no shadow on the background. No text, no logos, no watermark. Save as PNG to: {OUT}"),
 "extend":("Image 1 is a frame from the live LED screen. Do NOT redraw him: this is an outpainting job. Make a portrait 2:3 image where image 1 fills the TOP of the canvas at full width, completely unchanged - same man, same pose, same hands, same microphone, same lectern top, same blue background, same lighting, same framing of the head. "
   "Only ADD the area below image 1: continue the same dark lectern straight down to the stage floor (same width, same color and design), show the bottom of his navy trousers and black dress shoes on the floor behind/beside the lectern base, continue the same blue background down to a dark grey stage floor with a soft shadow. "
   "No new people, no text, no logos. Save as PNG to: {OUT}"),
 "fullonly":("Image 1 is the exact moment to recreate; images 2-3 show the same man for identity. Keep his face, glasses, hair, navy suit, white shirt, navy tie, lapel pin, expression, body angle and both arm and hand positions exactly as in image 1 (front view, body facing the camera, one hand raised in an open speaking gesture, the other hand reaching forward at waist height as if resting on a lectern edge). "
   "Pull the camera back to a full-body view, portrait 2:3, eye-level front view, the whole man from the top of his head to his black dress shoes, centered. REMOVE the lectern and the microphone completely - only the man, nothing in front of him. "
   "Plain light grey seamless studio background, soft even light, soft contact shadow under the shoes, nothing else in frame. No text, no logos, no watermark. Save as PNG to: {OUT}"),
 "fullpod":("Image 1 is the exact moment to recreate; images 2-3 show the same man for identity. Keep his face, glasses, hair, navy suit, white shirt, navy tie, lapel pin, expression and hand gesture exactly as in image 1. "
   "Pull the camera back to a full-body view, portrait 2:3, eye-level front view: the whole man from head to black dress shoes is visible, standing at the same dark modern lectern with the slim gooseneck microphone as in image 1. "
   "Place the lectern slightly to his left side of the frame so his legs and shoes are fully visible beside it; his one hand rests on the lectern top edge and the other makes the same open speaking gesture, mouth slightly open mid-sentence, looking toward the audience. "
   "Plain light grey seamless studio background, soft even light, soft contact shadow on the floor, nothing else in frame. No text, no logos, no watermark. Save as PNG to: {OUT}"),
 "full":FACE+("Create a realistic full-body photograph, portrait 2:3, of him standing and giving a speech: entire body visible from head to shoes, "
   "standing upright facing three-quarters toward camera, holding a handheld wireless microphone near his mouth with his right hand, left hand making an open explaining gesture, "
   "mouth slightly open mid-sentence, navy suit, white shirt, dark navy tie, black dress shoes. Even soft studio lighting, plain light grey seamless background, soft contact shadow under the feet, "
   "nothing else in the frame. No text, no logos, no watermark. Save as PNG to: {OUT}")}[kind].replace("{OUT}",str(out))
if out.exists(): print("GEN_FAIL 출력 이미 있음",out); sys.exit(1)
out.with_suffix(".prompt.txt").write_text(P,encoding="utf-8")
refs={"slim":["ref0.png","ref2.png","ref1.png"],"extend":["ref0.png"],"fullpod":["ref0.png","ref2.png","ref1.png"],"fullonly":["ref0.png","ref2.png","ref1.png"]}.get(kind,["ref2.png","ref1.png"])
cmd=["codex","exec","-m",model(),"--skip-git-repo-check"]+sum([["-i",str(Path(f).resolve())] for f in refs],[])+["-"]
r=subprocess.run(cmd,input=P,text=True,encoding="utf-8",capture_output=True,shell=sys.platform=="win32")
log=(r.stdout or "")+(r.stderr or ""); out.with_suffix(".log.txt").write_text(log,encoding="utf-8")
if not out.exists():
    m=re.search(r"session id:\s*([0-9a-f-]+)",log); d=Path.home()/".codex"/"generated_images"/(m.group(1) if m else "_none_")
    pngs=sorted(d.glob("*.png"),key=lambda f:f.stat().st_mtime) if d.exists() else []
    if pngs: shutil.copy2(pngs[-1],out); print("회수",pngs[-1])
if not out.exists(): print("GEN_FAIL exit",r.returncode); sys.exit(1)
from PIL import Image
print("GEN_OK",out,Image.open(out).size)
