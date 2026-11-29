# 저장 실패 알림 시험 대본 → steps_savefail.json
#   python mk_savefail_test.py && STEPS=steps_savefail.json node cdp3.mjs "<저장소>/index.html"
# 확인: 저장이 안 되면 화면 아래 빨간 줄(다른 알림이 떠도 남음)·닫을 때 경고·오류 기록 · [다시 저장] 실제 클릭(아직 안 되면 알림) ·
#   [백업 파일로 저장] 실제 클릭 → 방금 고친 것까지 파일에 · 저장이 되면 줄 사라짐 · 설정만 못 써도 업무는 저장됨 ·
#   「기록은 됐는데 거래가 취소됨」(저장 공간 가득)도 실패로 봄(예전엔 성공으로 봄)
# 일부러 저장을 실패시키므로 콘솔에 오류가 남음 — 단계 이름의 「(시험 오류)」는 run_all이 그 줄을 실패로 세지 않게 하는 표시
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;const vis=el=>!!el&&el.getBoundingClientRect().width>0;const ID=7992;const wf=()=>app.allData.workflows.find(w=>w.id===ID);"
     "app.checkBackupReminder=()=>{};const toast=()=>{const t=$('toast');return t&&t.classList.contains('show')?t.textContent:''};"
     "const full=()=>{const e=new Error('The quota has been exceeded.');e.name='QuotaExceededError';return e};")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def pt(label, js): S.append({'label': label, 'pt': True, 'js': P + js + E})
def click(): S.append({'clickpt': 1})
CENTER = "const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])"

step("A 준비 · 평소엔 줄 없음", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();"
     "app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);const mk=(t,i)=>{const o={text:t,indent:i,completed:false};app.ensureChecklistItemId(o);return o};"
     "app.allData.workflows.unshift({id:ID,type:'manual',title:'저장 시험',checklist:[mk('준비',0),mk('할 일 하나',1)],createdAt:new Date().toISOString()});"
     "await app.saveDataImmediate();app.filterWorkflows();await W(500);"
     "return [ok(!$('saveFailBar'),'빨간 줄 없음'),ok(app.hasUnsavedChanges===false,'저장됨'),ok((await app.dbManager.getProject(ID))?.title==='저장 시험','저장소에 있음')].join(' · ')")
step("B (시험 오류) 저장이 안 되면: 빨간 줄 · 닫을 때 경고 · 오류 기록", "window.__sp=app.dbManager.saveProject;app.dbManager.saveProject=async()=>{throw full()};"
     "wf().title='저장 시험 (고침)';app.saveData();await W(900);const bar=$('saveFailBar');const txt=bar?bar.textContent:'';"
     "app.showToast('success','✅','다른 알림');await W(200);const ev=new Event('beforeunload',{cancelable:true});window.dispatchEvent(ev);await W(300);"
     "const log=JSON.stringify(app._errLog||JSON.parse(localStorage.getItem('errLog_v1')||'[]')).includes('저장 실패');"
     "return [ok(vis(bar),'빨간 줄 보임'),ok(/저장하지 못했습니다/.test(txt)&&/저장 공간이 가득/.test(txt),'까닭: '+($('saveFailWhy')?.textContent||'')),ok(vis($('saveFailBar')),'다른 알림이 떠도 남음'),"
     "ok(app.hasUnsavedChanges===true&&ev.defaultPrevented,'닫으려 하면 브라우저가 물음'),ok(log||!!app._errLogAdd,'오류 기록'),ok((await app.dbManager.getProject(ID))?.title==='저장 시험','저장소는 예전 글')].join(' · ')", nocheck=True)
pt("C (시험 오류) [다시 저장] 누를 곳", "const el=$('saveFailRetryBtn');" + CENTER)
click()
step("C (시험 오류) [다시 저장] 실제 클릭: 아직 안 되면 알림 · 줄 그대로", "await W(900);return [ok(/아직 저장되지 않습니다/.test(toast()),'알림'),ok(vis($('saveFailBar')),'줄 그대로')].join(' · ')", nocheck=True)
pt("D (시험 오류) [백업 파일로 저장] 누를 곳", "window.__dl=null;app._downloadJsonFile=(o,n)=>{window.__dl={n,t:(o.data.workflows.find(w=>w.id===7992)||{}).title,type:o.type}};const el=$('saveFailBackupBtn');" + CENTER)
click()
step("D (시험 오류) [백업 파일로 저장] 실제 클릭 → 방금 고친 것까지 파일에", "await W(2500);const d=window.__dl||{};return [ok(d.type==='full_backup'&&/^전체백업_/.test(d.n||''),'전체 백업 파일: '+d.n),ok(d.t==='저장 시험 (고침)','고친 제목이 들어감'),"
     "ok(vis($('saveFailBar')),'줄은 저장될 때까지 남음')].join(' · ')", nocheck=True)
pt("E (시험 오류) [다시 저장] 누를 곳", "app.dbManager.saveProject=window.__sp;const el=$('saveFailRetryBtn');" + CENTER)
click()
step("E 저장이 되면: 줄 사라짐 · 알림", "await W(900);return [ok(!$('saveFailBar'),'빨간 줄 사라짐'),ok(/다시 저장되었습니다/.test(toast()),'알림'),ok(app.hasUnsavedChanges===false,'닫을 때 안 물음'),"
     "ok((await app.dbManager.getProject(ID))?.title==='저장 시험 (고침)','저장소에 고친 글')].join(' · ')")
step("F (시험 오류) 설정만 못 써도 업무는 저장됨", "const o=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===app.API_KEY_STORAGE)throw full();return o.call(this,k,v)};"
     "wf().title='저장 시험 (둘째)';let threw='';try{await app.saveDataImmediate()}catch(e){threw=e.message}const why=$('saveFailWhy')?.textContent||'';const saved=(await app.dbManager.getProject(ID))?.title;"
     "Storage.prototype.setItem=o;await app.saveDataImmediate();await W(300);"
     "return [ok(!threw,'멈추지 않음'),ok(/설정/.test(why),'줄에 「설정」: '+why),ok(saved==='저장 시험 (둘째)','업무는 저장됨(예전엔 여기서 멈춰 업무도 안 됨)'),ok(!$('saveFailBar'),'풀리면 줄 사라짐')].join(' · ')")
step("G (시험 오류) 기록은 됐는데 거래가 취소되면(저장 공간 가득) 실패로 봄", "const op=IDBObjectStore.prototype.put;IDBObjectStore.prototype.put=function(...a){const r=op.apply(this,a);if(this.name==='projects')r.addEventListener('success',()=>{try{this.transaction.abort()}catch(e){}});return r};"
     "wf().title='저장 시험 (셋째)';await app.saveDataImmediate();await W(300);const bar=vis($('saveFailBar'));const db=(await app.dbManager.getProject(ID))?.title;"
     "IDBObjectStore.prototype.put=op;await app.saveDataImmediate();await W(300);"
     "return [ok(bar,'빨간 줄 뜸(예전엔 성공으로 봄)'),ok(db==='저장 시험 (둘째)','저장소엔 안 들어갔음'),ok(!$('saveFailBar')&&(await app.dbManager.getProject(ID))?.title==='저장 시험 (셋째)','풀리면 저장·줄 사라짐')].join(' · ')", nocheck=True)
step("정리", "app.hideToast();app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);await app.saveDataImmediate();app.filterWorkflows();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps_savefail.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps_savefail.json', len(S))
