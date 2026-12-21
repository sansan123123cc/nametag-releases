# 이름표 학습 결과 → 편집기가 쓰는 애니 seg 모델 자리(데이터폴더\models\local_ntd11_seg_v5.bin)로 넣기 (MK10)
#   python install.py         : out\ntd11_seg_v5_1024.onnx 를 넣음 · 있던 건 models\_이전\ 으로
#   python install.py --undo  : models\_이전\ 의 가장 최근 것으로 되돌림 (지금 것도 _이전 으로)
import os, sys, json, shutil, time, glob
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(os.path.dirname(HERE),'models'); OLD=os.path.join(D,'_이전')
KEY='local:ntd11_seg_v5'; BIN=os.path.join(D,'local_ntd11_seg_v5.bin'); JSN=os.path.join(D,'local_ntd11_seg_v5.json')
def stash(tag):
    os.makedirs(OLD,exist_ok=True); st=time.strftime('%Y%m%d_%H%M%S')
    if os.path.exists(BIN):
        shutil.move(BIN,os.path.join(OLD,f'{st}_{tag}.bin'))
        if os.path.exists(JSN): shutil.move(JSN,os.path.join(OLD,f'{st}_{tag}.json'))
def put(src,name,imgsz):
    shutil.copy(src,BIN+'.쓰는중'); os.replace(BIN+'.쓰는중',BIN)
    json.dump({'name':name,'imgsz':imgsz,'t':int(time.time()*1000),'key':KEY,'size':os.path.getsize(BIN)},open(JSN,'w',encoding='utf8'),ensure_ascii=False)
def main():
    os.makedirs(D,exist_ok=True)
    if '--undo' in sys.argv:
        c=sorted(glob.glob(os.path.join(OLD,'*.bin')),key=os.path.getmtime)
        if not c: print('되돌릴 이전 모델이 없다 (models\\_이전 비어 있음)'); return 1
        last=c[-1]; meta={}
        try: meta=json.load(open(last[:-4]+'.json',encoding='utf8'))
        except Exception: pass
        tmp=last+'.꺼냄'; shutil.move(last,tmp); stash('되돌리기전')
        put(tmp,meta.get('name') or '애니 seg · 이전 모델',meta.get('imgsz') or 1024); os.remove(tmp)
        try: os.remove(last[:-4]+'.json')
        except Exception: pass
        print('되돌림 →',meta.get('name') or os.path.basename(last)); print('이름표를 껐다 켜면 이 모델을 쓴다.'); return 0
    src=os.path.join(HERE,'out','ntd11_seg_v5_1024.onnx')
    if not os.path.exists(src): print('학습 결과가 없다 (out\\ntd11_seg_v5_1024.onnx) · 먼저 학습'); return 1
    n=0
    try: n=len(os.listdir(os.path.join(HERE,'dataset','images','train')))+len(os.listdir(os.path.join(HERE,'dataset','images','val')))
    except Exception: pass
    stash('교체전')
    put(src,'애니 seg · 학습본 %s (%d장)'%(time.strftime('%Y-%m-%d'),n),1024)
    print('새 모델 넣음 →',BIN); print('이전 모델은 models\\_이전 에 있다 (메뉴 [학습 → 이전 모델로 되돌리기]).'); print('이름표를 껐다 켜면 새 모델을 쓴다.'); return 0
if __name__=='__main__': sys.exit(main() or 0)
