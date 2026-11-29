# 자동 백업(다운로드 폴더에 저절로) · [지금 백업하기](저장할 곳 고르기) 시험 대본 → steps_autobackup.json
#   python mk_autobackup_test.py && STEPS=steps_autobackup.json node cdp3.mjs "<저장소>/index.html"
# 브라우저의 내려받기·저장 창은 시험에서 볼 수 없어, 내려받기(_downloadBlob·_downloadJsonFile)와 저장 창(showSaveFilePicker)만 가로채 내용을 확인함.
# 나머지(달라졌는지 가리기·하루 한 번·다시 켠 뒤 저절로·복원)는 실제 코드 그대로.
# 확인: [켜기] 실제 클릭 → 첫 파일(전체 백업과 같은 모양)·상태 줄 · 그대로면 안 받음 · 같은 날은 바뀌어도 안 받음 · 날이 바뀌면 받음 · 30개째 알림 ·
#   업무 0개면 안 받음 · 내려받기 실패 알림(마지막 백업 날짜 그대로) · 새로 고침 뒤 6초에 저절로 · 자료를 다 지우고 그 파일로 복원 · [끄기] 실제 클릭 → [되돌리기] ·
#   뺀 「폴더」 방식을 켜 두었던 PC는 켜진 채로 이어짐(허락을 묻지 않음) ·
#   [지금 백업하기] 실제 클릭 → 저장 창에서 고른 곳에 씀 / 창을 닫으면 아무 일 없음 / 고른 곳에 못 쓰면 다운로드 폴더로 / 빨간 줄·알림의 단추는 창 없이 바로
# D는 일부러 내려받기를 실패시켜 콘솔에 오류가 남음 — 단계 이름의 「(시험 오류)」는 run_all이 그 줄을 실패로 세지 않게 하는 표시
# 「정한 폴더에 저장」(showDirectoryPicker) 방식은 2026-11-29에 뺌: 내 PC 파일(file://)로 열면 브라우저가 폴더 허락을 기억하지 않아 켤 때마다 물었음
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;const vis=el=>!!el&&el.offsetParent!==null;"
     "app.checkBackupReminder=()=>{};window.confirm=()=>true;"
     "window.__dl=window.__dl||[];window.__dj=window.__dj||[];const dl=window.__dl;const dj=window.__dj;"
     "if(!window.__dlFail)app._downloadBlob=(b,n)=>{dl.push({n,b})};app._downloadJsonFile=(o,n,c)=>{dj.push({n,o,c})};"
     "const dlRead=async i=>JSON.parse(await dl[i].b.text());"
     "const today='업무내비게이터_자동백업_'+localDateStr()+'.json';"
     "const toast=()=>{const t=$('toast');return t&&t.classList.contains('show')?t.textContent:''};"
     "const back=h=>{localStorage.setItem('autoBackupLast',new Date(Date.now()-h*3600000).toISOString())};"
     "const clearUi=()=>{app.hideDeadlineBanner?.();document.getElementById('dbBackdrop')?.remove();document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'))};")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def pt(label, js): S.append({'label': label, 'pt': True, 'js': P + js + E})
def click(): S.append({'clickpt': 1})
CENTER = "const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])"
KEYS = "['autoBackupFolderName','autoBackupMode','autoBackupDlCount','autoBackupLast','autoBackupSig','autoBackupSize','lastBackupTime']"

step("A 준비: 연습 업무 · 환경설정(꺼져 있음)", "clearUi();$('welcomeModal')?.remove();localStorage.setItem('welcomeShown','1');localStorage.setItem('deadlineNotifyMode','off');"   # 마감 알림 창이 복원 뒤 단추를 덮지 않게
     + KEYS + ".forEach(k=>localStorage.removeItem(k));await app.insertPracticeWorkflows();await W(2500);app.openPreferences('backup');await W(700);"
     "const row=$('abOnBtn')?.closest('.prefs-row');"
     "return [ok(vis($('abOnBtn')),'[켜기] 보임'),ok(!$('abStatus')&&!$('abOffBtn'),'상태 줄·[끄기] 없음(꺼짐)'),ok(row&&row.querySelectorAll('button').length===1,'단추는 하나'),"
     "ok(/날마다 한 번, 다운로드 폴더에 저절로 저장/.test(row?.textContent||''),'안내 글'),ok(app.allData.workflows.length>=2,'업무 '+app.allData.workflows.length+'개')].join(' · ')")
pt("A [켜기] 누를 곳", "dl.length=0;const el=$('abOnBtn');" + CENTER)
click()
step("A [켜기] 실제 클릭 → 첫 백업 파일", "await W(3500);const b=dl.length?await dlRead(0):{};const m=await app._buildFullBackupObject();app._hideProgress();const st=$('abStatus')?.textContent||'';const row=$('abOffBtn')?.closest('.prefs-row');"
     "return [ok(app._abOn(),'켜짐'),ok(dl.length===1&&dl[0].n===today,'내려받은 파일: '+dl.map(x=>x.n).join(',')),ok(b.type==='full_backup','전체 백업 모양'),ok((b.data?.workflows||[]).length===app.allData.workflows.length,'업무 수 같음'),"
     "ok(Object.keys(b).sort().join()===Object.keys(m).sort().join(),'[지금 백업하기]와 같은 칸'),ok(Object.keys(b.attachmentsData||{}).length+Object.keys(b.formsData||{}).length+((b.repoDocumentsData||{}).files||[]).length>0,'파일도 담김'),"
     "ok(/^마지막 저장/.test(st)&&/(KB|MB)/.test(st),'상태 줄: '+st),ok(/날마다 한 번, 다운로드 폴더에 저절로 저장합니다. 오래된 파일은 가끔 지워 주세요/.test(row?.textContent||''),'안내 글'),"
     "ok(vis($('abOffBtn'))&&!$('abOnBtn')&&row.querySelectorAll('button').length===1,'단추는 [끄기] 하나'),ok(/다운로드 폴더에 첫 백업 파일/.test(toast()),'알림'),"
     "ok(localDateStr(new Date(localStorage.getItem('lastBackupTime')))===localDateStr(),'마지막 백업 날짜 기록')].join(' · ')", shot='ab_on_prefs.png')
step("B 하루에 한 번만 · 날이 바뀌면 저절로 · 30개째 알림", "app.hideToast();dl.length=0;const r1=await app.abRun();const w=app.allData.workflows[0];w.title=w.title+' ◆';await app.saveDataImmediate();const r2=await app.abRun();"
     "back(30);const r3=await app.abRun();await W(300);const t3=toast();const b=dl.length?await dlRead(dl.length-1):{};"
     "localStorage.setItem('autoBackupDlCount','29');w.title=w.title+'◆';await app.saveDataImmediate();back(30);const r4=await app.abRun();await W(300);const t4=toast();"
     "return [ok(r1==='same','그대로면 안 받음('+r1+')'),ok(r2==='soon','같은 날은 바뀌어도 안 받음('+r2+')'),ok(r3==='saved'&&dl.length>=1,'날이 바뀌면 받음('+r3+')'),ok((b.data?.workflows||[]).some(x=>/ ◆$/.test(x.title)),'파일에 바뀐 제목'),"
     "ok(/오늘 백업 파일을 다운로드 폴더에 저장/.test(t3),'알림: '+t3),ok(r4==='saved'&&/30개쯤 쌓였습니다/.test(t4),'30개째 알림: '+t4.slice(0,40)),ok(dl.length===2,'내려받은 파일 '+dl.length+'개')].join(' · ')")
step("C 업무가 0개면 받지 않음", "dl.length=0;const keep=app.allData.workflows;app.allData.workflows=[];let r;try{r=await app.abRun({force:true})}finally{app.allData.workflows=keep}"
     "return [ok(r==='empty','안 받음('+r+')'),ok(dl.length===0,'파일 없음')].join(' · ')", nocheck=True)
step("D (시험 오류) 내려받지 못할 때: 알림 · 마지막 백업 날짜 그대로", "app.hideToast();window.__dlFail=1;app._downloadBlob=()=>{throw new Error('내려받기가 막혔습니다')};await W(1100);"
     "const lb=localStorage.getItem('lastBackupTime');app._abWarned=false;back(30);const w=app.allData.workflows[0];w.title=w.title+'◆';await app.saveDataImmediate();const r=await app.abRun();const lb2=localStorage.getItem('lastBackupTime');await W(300);const t=toast();"
     "app.openPreferences('backup');await W(600);const st=$('abStatus')?.textContent||'';const red=$('abStatus')?.style.color||'';"
     "window.__dlFail=0;app._downloadBlob=(b,n)=>{dl.push({n,b})};const r2=await app.abRun();await W(400);const st2=$('abStatus')?.textContent||'';"
     "return [ok(r==='error','실패('+r+')'),ok(/자동 백업을 하지 못했습니다/.test(t)&&/백업 설정 열기/.test(t),'알림'),ok(lb2===lb,'마지막 백업 날짜 그대로'),ok(/저장하지 못했습니다/.test(st)&&!!red,'상태 줄 빨강: '+st.slice(0,40)),"
     "ok(r2==='saved'&&/^마지막 저장/.test(st2),'풀리면 다시 됨('+r2+')')].join(' · ')")
step("E 새로 고침 준비: 어제 백업한 것처럼 · 자료 바꿈", "app.closeModal('prefsModal');app.hideToast();const w=app.allData.workflows[0];w.title=w.title+' ★';await app.saveDataImmediate();back(30);localStorage.setItem('__ab_t',w.title);"
     "localStorage.setItem('__ab_n',String(app.allData.workflows.length));return 'ok'")
S.append({'reload': 1})
step("E 새로 고침 뒤: 아무것도 묻지 않고 6초 뒤 저절로", "$('welcomeModal')?.remove();await W(7000);const t=localStorage.getItem('__ab_t');const b=dl.length?await dlRead(0):{};"
     "return [ok(app._abOn(),'켜짐 기억'),ok(dl.length===1&&dl[0].n===today,'저절로 내려받음: '+dl.map(x=>x.n).join(',')),ok((b.data?.workflows||[]).some(w=>w.title===t),'파일에 바뀐 제목'),"
     "ok(!/허락/.test(toast()),'허락을 묻지 않음'),ok(app._abState?.kind==='ok','상태 정상'),ok(!$('bkProgressOverlay')||$('bkProgressOverlay').style.display==='none','화면 안 가림')].join(' · ')")
step("F 자료가 사라졌다 치고 → 자동 백업 파일로 복원", "const n=+localStorage.getItem('__ab_n');const t=localStorage.getItem('__ab_t');const txt=await dl[0].b.text();"
     "app._allowMassDelete=true;app.allData.workflows=[];await app.saveDataImmediate();const gone=(await app.dbManager.getAllProjects()).length;"
     "app._restoreFromFile([new File([txt],today)]);await W(7000);const ws=app.allData.workflows;"
     "return [ok(gone===0,'자료 모두 사라짐'),ok(ws.length===n,'복원 뒤 업무 '+ws.length+'/'+n+'개'),ok(ws.some(w=>w.title===t),'바뀐 제목 그대로'),ok((await app.dbManager.getAllProjects()).length===n,'저장소에도 있음')].join(' · ')")
step("G [끄기] 준비", "clearUi();app.openPreferences('backup');await W(700);return ok(vis($('abOffBtn')),'[끄기] 보임')")
pt("G [끄기] 누를 곳", "await W(1500);const el=$('abOffBtn');" + CENTER)   # 복원 뒤 다시 그려질 수 있어 잠깐 기다린 뒤 잼
click()
step("G [끄기] 실제 클릭 → 꺼짐 · [되돌리기]", "await W(900);const t=toast();const off=!app._abOn()&&vis($('abOnBtn'))&&!$('abOffBtn');const r=await app.abRun({force:true});"
     "$('toastMessage').querySelector('button').click();await W(900);"
     "return [ok(off,'꺼짐(묻지 않음)'),ok(r==='off','꺼진 동안엔 안 받음('+r+')'),ok(/다운로드 폴더에 있는 백업 파일은 그대로/.test(t)&&/되돌리기/.test(t),'알림 [되돌리기]'),ok(app._abOn()&&vis($('abOffBtn')),'[되돌리기] → 다시 켜짐')].join(' · ')")
step("H 준비: 뺀 「폴더」 방식을 켜 두었던 PC인 척", "app.closeModal('prefsModal');app.hideToast();localStorage.removeItem('autoBackupMode');localStorage.setItem('autoBackupFolderName','예전 폴더');return 'ok'")
S.append({'reload': 1})
step("H 새로 고침 뒤: 켜진 채로 이어짐 · 허락을 묻지 않음", "$('welcomeModal')?.remove();await W(7000);clearUi();app.openPreferences('backup');await W(700);"
     "return [ok(app._abOn(),'켜짐'),ok(!localStorage.getItem('autoBackupFolderName'),'예전 기록 지움'),ok(!/허락/.test(toast()),'허락을 묻지 않음'),ok(vis($('abOffBtn'))&&/^마지막 저장/.test($('abStatus')?.textContent||''),'환경설정: 켜짐 · '+($('abStatus')?.textContent||''))].join(' · ')")

# ── [지금 백업하기] — 저장할 곳을 고르는 창
PICK = ("window.__pk=[];window.__pkAsk=0;window.showSaveFilePicker=async(o)=>{window.__pkAsk++;window.__pkOpt=o;if(window.__pkMode==='cancel'){const e=new Error('The user aborted a request.');e.name='AbortError';throw e}"
        "return {name:'내가 고른 이름.json',createWritable:async()=>{if(window.__pkMode==='fail')throw new Error('쓸 수 없는 곳');const parts=[];return {write:async b=>{parts.push(b)},close:async()=>{window.__pk.push(new Blob(parts))}}}}};")
pt("I [지금 백업하기] 누를 곳", "app.hideToast();dj.length=0;dl.length=0;window.__pkMode='ok';" + PICK + "const el=$('backupFullBtn');" + CENTER)
click()
step("I [지금 백업하기] 실제 클릭 → 저장 창에서 고른 곳에 씀", "await W(3500);const raw=window.__pk.length?await window.__pk[0].text():'{}';const b=JSON.parse(raw);const auto=new Blob([JSON.stringify(await app._buildFullBackupObject())]).size;app._hideProgress();const o=window.__pkOpt||{};const row=$('backupFullBtn').closest('.prefs-row');"
     "return [ok(window.__pkAsk===1,'저장 창 한 번'),ok(/^전체백업_\\d{4}-\\d{2}-\\d{2}_v/.test(o.suggestedName||'')&&o.startIn==='documents','권하는 이름: '+o.suggestedName),ok(b.type==='full_backup'&&(b.data?.workflows||[]).length===app.allData.workflows.length,'고른 곳에 전체 백업 · 업무 '+(b.data?.workflows||[]).length+'개'),"
     "ok(dj.length===0&&dl.length===0,'다운로드 폴더에는 안 받음'),ok(raw.indexOf(String.fromCharCode(10))<0&&Math.abs(window.__pk[0].size-auto)<auto*0.01,'빈칸 없이 적음 — 자동 백업과 같은 크기('+Math.round(window.__pk[0].size/1024)+'KB · '+Math.round(auto/1024)+'KB)'),ok(/전체 백업 완료 — 「내가 고른 이름.json」/.test(toast()),'알림: '+toast().slice(0,40)),ok(/누르면 저장할 곳을 고릅니다/.test(row.textContent),'안내 글'),"
     "ok(!$('backupFullBtn').disabled&&$('backupFullBtn').textContent==='지금 백업하기','단추 되돌아옴')].join(' · ')")
pt("I 저장 창을 그냥 닫을 때 누를 곳", "app.hideToast();window.__pk=[];window.__pkAsk=0;window.__pkMode='cancel';const el=$('backupFullBtn');" + CENTER)
click()
step("I 저장 창을 닫으면 아무 일 없음", "await W(1500);return [ok(window.__pkAsk===1,'저장 창은 떴음'),ok(window.__pk.length===0&&dj.length===0,'파일 없음'),ok(!toast(),'알림 없음'),ok(!$('backupFullBtn').disabled&&$('backupFullBtn').textContent==='지금 백업하기','단추 그대로')].join(' · ')")
pt("I 고른 곳에 못 쓸 때 누를 곳", "app.hideToast();window.__pkAsk=0;window.__pkMode='fail';const el=$('backupFullBtn');" + CENTER)
click()
step("I 고른 곳에 못 쓰면 다운로드 폴더에 받음 · 빨간 줄·알림의 단추는 창 없이 바로", "await W(3500);const t=toast();const n1=dj.length;const name=dj[0]?.n||'';const type=dj[0]?.o?.type;window.__c1=dj[0]?.c;"
     "window.__pkAsk=0;window.__pkMode='ok';dj.length=0;await app._backupFull({});await W(300);"
     "return [ok(n1===1&&/^전체백업_/.test(name)&&type==='full_backup','다운로드 폴더에 받음: '+name),ok(dj.length===1&&dj[0].c===true&&window.__c1===true,'빈칸 없이 적음'),ok(/고른 곳에 저장하지 못해 다운로드 폴더에 저장했습니다/.test(t),'알림'),"
     "ok(window.__pkAsk===0&&dj.length===1,'창 없이 바로 받음(빨간 줄·알림의 단추)')].join(' · ')")
step("정리", "app.abTurnOff();app.hideToast();app.closeModal('prefsModal');" + KEYS.replace("]", ",'__ab_t','__ab_n','deadlineNotifyMode']") + ".forEach(k=>localStorage.removeItem(k));return 'ok'")

json.dump(S, open(os.path.join(here, 'steps_autobackup.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps_autobackup.json', len(S))
