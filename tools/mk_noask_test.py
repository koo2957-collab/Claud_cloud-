# 묻는 창 줄이기 시험 대본 → steps3.json      python mk_noask_test.py
#   되돌릴 수 있는 일은 묻지 않고(confirm이 한 번도 안 불림) 알림 [되돌리기]:
#   A 항목 서식 지우기 — 목록에서 바로 빠짐 · 파일은 아직 안 지움 · [되돌리기] 실제 클릭 → 제자리 · Ctrl+Z 실제 키 · 12초 뒤에야 파일 지움(그 뒤엔 Ctrl+Z 안 먹음)
#   B 자료실 폴더 지우기 — 안의 폴더도 · [실행 취소] 실제 클릭 → 그대로   C 건너뛰기 취소(이 항목만, 원본 없음) → [되돌리기]   D 템플릿 삭제 → [되돌리기]
#   E 되돌릴 수 없는 일(휴지통 영구 삭제)은 여전히 물음
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;app.checkBackupReminder=()=>{};const ID=7996;"
     "window.__asked=window.__asked||0;window.confirm=()=>{window.__asked++;return false};"
     "window.__del=window.__del||[];if(!app.dbManager.__df){app.dbManager.__df=app.dbManager.deleteFile.bind(app.dbManager);app.dbManager.deleteFile=async(st,id)=>{window.__del.push(st+':'+id)}}"
     "const wf=()=>app.allData.workflows.find(w=>w.id===ID);const fm=()=>(wf().checklist[1].formats||[]).map(f=>f.name);"
     "const toast=()=>{const t=$('toast');return t&&t.classList.contains('show')?t.textContent:''};const tbtn=()=>$('toastMessage').querySelector('button');")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def click(label, js): S.append({'label': label, 'pt': True, 'js': P + 'const el=' + js + ';const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])' + E}); S.append({'clickpt': 1})

step("A 준비 · 서식 지우기: 묻지 않음 · 바로 빠짐 · 파일은 아직", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();localStorage.setItem('deadlineNotifyMode','off');"
     "const mk=(t,i,o={})=>{const it=Object.assign({text:t,indent:i,completed:false},o);app.ensureChecklistItemId(it);return it};"
     "app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);const F=n=>({name:n,id:'nf_'+n,size:10,inIndexedDB:true});"
     "app.allData.workflows.unshift({id:ID,type:'manual',title:'묻지 않기 시험',createdAt:new Date().toISOString(),checklist:[mk('단계',0),mk('서식 있는 할 일',1,{formats:[F('가.hwpx'),F('나.hwpx'),F('다.hwpx')]}),mk('주인 없는 건너뜀',1,{skipped:true,skipReason:'옛 버튼 (없어진 항목)',skipActionId:'gone'})]});"
     "await app.saveDataImmediate();app.filterWorkflows();app.focusWorkflow(ID);await W(1200);window.__asked=0;window.__del.length=0;"
     "await app.removeMainChecklistFormat(ID,1,1);await W(400);const t=toast();"
     "return [ok(window.__asked===0,'묻지 않음'),ok(fm().join()==='가.hwpx,다.hwpx','바로 빠짐: '+fm().join()),ok(/「나.hwpx」을 지웠습니다/.test(t)&&/되돌리기/.test(t),'알림 [되돌리기]'),ok(window.__del.length===0,'파일은 아직 안 지움')].join(' · ')")
click("A [되돌리기] 누를 곳", "tbtn()")
step("A [되돌리기] 실제 클릭 → 제자리로 · 파일 그대로", "await W(600);return [ok(fm().join()==='가.hwpx,나.hwpx,다.hwpx','제자리: '+fm().join()),ok(window.__del.length===0,'파일 안 지움')].join(' · ')")
step("A 다시 지우고", "await app.removeMainChecklistFormat(ID,1,0);await W(300);app.hideToast();document.activeElement&&document.activeElement.blur&&document.activeElement.blur();return ok(fm().join()==='나.hwpx,다.hwpx',fm().join())")
S.append({'key': 'z', 'vk': 90, 'mods': 2})
step("A Ctrl+Z 실제 키 → 되돌아옴", "await W(600);return [ok(fm().join()==='가.hwpx,나.hwpx,다.hwpx','제자리: '+fm().join()),ok(window.__asked===0,'묻지 않음')].join(' · ')")
step("A 지우고 12초 넘게 둠 → 그때 파일 지움 · 그 뒤 Ctrl+Z는 안 먹음", "await app.removeMainChecklistFormat(ID,1,2);const before=window.__del.length;await W(12800);const d=window.__del.slice();"
     "return [ok(before===0,'바로는 안 지움'),ok(d.length===1&&d[0]==='formFiles:nf_다.hwpx','12초 뒤 파일 지움: '+d.join()),ok(!app._undoLast,'되돌리기 닫힘'),ok(fm().join()==='가.hwpx,나.hwpx',fm().join())].join(' · ')", nocheck=True)
step("B 자료실 폴더 지우기: 묻지 않음 · 안의 폴더도", "app.exitFocusMode();await W(400);await app.openDocumentRepo();await W(900);const fs=app._getDocumentRepoFolders();window.__n0=fs.length;"
     "app._fbSaveFolderStore('repo',fs.concat([{id:880001,name:'지울 폴더',parentId:null,order:99},{id:880002,name:'안쪽 폴더',parentId:880001,order:0}]));await app._fbRender('repo');await W(400);window.__asked=0;"
     "await app._fbDeleteFolderTree('repo',880001);await W(500);const names=app._getDocumentRepoFolders().map(f=>f.name);const t=toast();"
     "return [ok(window.__asked===0,'묻지 않음'),ok(!names.includes('지울 폴더')&&!names.includes('안쪽 폴더'),'둘 다 지워짐'),ok(/「지울 폴더」 폴더를 지웠습니다/.test(t)&&/안의 폴더 1개도/.test(t)&&/실행 취소/.test(t),'알림: '+t.slice(0,40))].join(' · ')")
click("B [실행 취소] 누를 곳", "tbtn()")
step("B [실행 취소] 실제 클릭 → 폴더 둘 다 돌아옴", "await W(900);const fs=app._getDocumentRepoFolders();const r=ok(fs.some(f=>f.id===880001)&&fs.find(f=>f.id===880002)?.parentId===880001,'돌아옴');"
     "app._fbSaveFolderStore('repo',fs.filter(f=>f.id!==880001&&f.id!==880002));app.closeModal('documentRepoModal');app.hideToast();await W(300);return r")
step("C 건너뛰기 취소(이 항목만 · 원본 없음): 묻지 않음", "app.focusWorkflow(ID);await W(1000);window.__asked=0;app.undoBranchOptionFromSkippedItem(ID,2);await W(500);const it=wf().checklist[2];const t=toast();"
     "return [ok(window.__asked===0,'묻지 않음'),ok(!it.skipped&&!it.skipActionId,'풀림'),ok(/건너뛰기를 취소했습니다/.test(t)&&/되돌리기/.test(t),'알림 [되돌리기]')].join(' · ')")
click("C [되돌리기] 누를 곳", "tbtn()")
step("C [되돌리기] 실제 클릭 → 다시 건너뜀", "await W(600);const it=wf().checklist[2];return ok(it.skipped===true&&it.skipActionId==='gone'&&/옛 버튼/.test(it.skipReason||''),'까닭까지 그대로: '+it.skipReason)")
step("D 템플릿 삭제: 묻지 않음 → [되돌리기]", "app.exitFocusMode();await W(300);app.allData.templates=(app.allData.templates||[]).concat([{id:880011,name:'시험 템플릿 1',checklist:[]},{id:880012,name:'시험 템플릿 2',checklist:[]}]);window.__asked=0;"
     "app.deleteTemplate(880011);await W(400);const gone=!app.allData.templates.some(t=>t.id===880011);const t=toast();tbtn().click();await W(400);const ids=app.allData.templates.map(t=>t.id).filter(i=>i>=880011);"
     "app.allData.templates=app.allData.templates.filter(t=>t.id<880011);app.hideToast();"
     "return [ok(window.__asked===0,'묻지 않음'),ok(gone&&/「시험 템플릿 1」을 지웠습니다/.test(t),'지움 + 알림'),ok(ids.join()==='880011,880012','[되돌리기] → 제자리: '+ids.join())].join(' · ')", nocheck=True)
step("E 되돌릴 수 없는 일은 여전히 물음(휴지통 영구 삭제)", "const w=wf();w.isDeleted=true;w.deletedAt=new Date().toISOString();window.__asked=0;await app.trashDeleteOne(ID);await W(300);const still=!!wf();w.isDeleted=false;delete w.deletedAt;"
     "return [ok(window.__asked===1,'물음('+window.__asked+'번)'),ok(still,'[취소]면 안 지움')].join(' · ')", nocheck=True)
step("정리", "app.hideToast();app.dbManager.deleteFile=app.dbManager.__df;delete app.dbManager.__df;app._allowMassDelete=true;app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);await app.saveDataImmediate();app.filterWorkflows();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps3.json', len(S))
