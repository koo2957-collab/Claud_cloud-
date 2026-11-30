# 달력 내보내기(.ics) 시험 대본 → steps3.json      python mk_ics_test.py
#   일정 창 [달력 파일로 저장] 실제 클릭 → 내려받는 파일(_downloadBlob을 가로챔)의 글을 확인:
#   남은 마감만(끝난 할 일·건너뛴 할 일 빼고) · 업무 전체 마감 + 할 일 마감 · 날짜(하루 종일, 끝은 다음 날) · 제목·설명 · 쉼표·세미콜론·줄바꿈 처리 ·
#   줄 끝 CRLF · 한 줄 75바이트 넘지 않음(한글은 글자 단위로 접음) · 번호(UID)가 다시 내보내도 같음 · 전날 아침 9시 알림 ·
#   업무 하나만 고르면 그 업무 것만 · 남은 마감이 없으면 파일 없이 알림
# 알림 글은 화면에서 읽지 않고 showToast에 들어온 글을 모아 확인(켤 때 뜨는 다른 알림이 덮어도 흔들리지 않게 — 전체 시험에서 두 번 떨어졌던 까닭)
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;app.checkBackupReminder=()=>{};const ID=7997,ID2=7998;"
     "window.__dl=window.__dl||[];app._downloadBlob=(b,n)=>{window.__dl.push({n,b})};const dl=window.__dl;"
     "if(!app.__st){app.__st=app.showToast.bind(app);window.__toasts=[];app.showToast=(...a)=>{window.__toasts.push(String(a[2]));return app.__st(...a)}}const toast=()=>(window.__toasts||[]).join(' ‖ ');"
     "const day=n=>localDateStr(new Date(Date.now()+n*864e5));const ymd=d=>d.replace(/-/g,'');"
     "const unfold=t=>t.replace(/\\r\\n /g,'');const evs=t=>unfold(t).split('BEGIN:VEVENT').slice(1).map(x=>Object.fromEntries(x.split('BEGIN:VALARM')[0].split('\\r\\n').filter(l=>l.indexOf(':')>0).map(l=>[l.slice(0,l.indexOf(':')),l.slice(l.indexOf(':')+1)])));")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def click(label, js): S.append({'label': label, 'pt': True, 'js': P + 'const el=' + js + ';const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])' + E}); S.append({'clickpt': 1})

step("A 준비: 마감이 있는 업무 둘 · 일정 창", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();localStorage.setItem('deadlineNotifyMode','off');"
     "const mk=(t,i,o={})=>{const it=Object.assign({text:t,indent:i,completed:false},o);app.ensureChecklistItemId(it);return it};"
     "app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID&&w.id!==ID2);"
     "app.allData.workflows.unshift({id:ID,type:'manual',title:'소모품 구매, 3분기; 긴 제목으로 줄 접기를 시험하는 업무입니다 가나다라마바사아자차카타파하',deadline:day(20),createdAt:new Date().toISOString(),"
     "checklist:[mk('준비',0),mk('견적서 받기',1,{deadline:day(3)}),mk('끝낸 일',1,{deadline:day(4),completed:true,completedAt:new Date().toISOString()}),mk('건너뛴 일',1,{deadline:day(5),skipped:true,skipReason:'해당 없음'}),mk('마감 없는 일',1)]});"
     "app.allData.workflows.unshift({id:ID2,type:'manual',title:'월간 보고',deadline:day(9),createdAt:new Date().toISOString(),checklist:[mk('작성',0),mk('자료 모으기',1,{deadline:day(7)})]});"
     "await app.saveDataImmediate();app.filterWorkflows();app.openSchedule();await W(900);dl.length=0;const b=$('schedIcsBtn');"
     "return [ok(!!b&&b.getBoundingClientRect().width>0,'[달력 파일로 저장] 보임'),ok(/Outlook/.test(b?.title||''),'말풍선 안내')].join(' · ')", shot='ics_sched.png')
click("B [달력 파일로 저장] 누를 곳", "$('schedIcsBtn')")
step("B 실제 클릭 → 달력 파일", "await W(900);const f=dl[0]||{};const t=f.b?await f.b.text():'';window.__ics=t;const mine=evs(t).filter(e=>/wn-(7997|7998)-/.test(e.UID));const sum=mine.map(e=>e.SUMMARY);"
     "const lines=t.split('\\r\\n');const maxB=Math.max(...lines.map(l=>new TextEncoder().encode(l).length));const a=mine.find(e=>/견적서 받기/.test(e.SUMMARY))||{};const w=mine.find(e=>/^\\[마감\\] 소모품/.test(e.SUMMARY))||{};"
     "return [ok(/^업무내비게이터_마감일_\\d{4}-\\d{2}-\\d{2}\\.ics$/.test(f.n||'')&&/text\\/calendar/.test(f.b?.type||''),'파일: '+f.n),ok(t.indexOf('BEGIN:VCALENDAR\\r\\nVERSION:2.0')===0&&/END:VCALENDAR\\r\\n$/.test(t),'달력 파일 모양'),"
     "ok(mine.length===4,'남은 마감 4건(업무 2 + 할 일 2): '+mine.length),ok(!sum.some(x=>/끝낸 일|건너뛴 일|마감 없는/.test(x)),'끝난·건너뛴·마감 없는 일은 없음'),"
     "ok(a['DTSTART;VALUE=DATE']===ymd(day(3))&&a['DTEND;VALUE=DATE']===ymd(day(4)),'하루 종일: '+a['DTSTART;VALUE=DATE']+'~'+a['DTEND;VALUE=DATE']),"
     "ok(/소모품 구매\\\\, 3분기\\\\; 긴 제목/.test(w.SUMMARY||''),'쉼표·세미콜론 처리'),ok(/업무: /.test(a.DESCRIPTION||'')&&/\\\\n/.test(a.DESCRIPTION||''),'설명 줄바꿈 처리'),"
     "ok(maxB<=75&&!/[^\\r]\\n/.test(t),'줄 끝 CRLF · 가장 긴 줄 '+maxB+'바이트'),ok(/TRIGGER:-PT15H/.test(t)&&(t.match(/BEGIN:VALARM/g)||[]).length===evs(t).length,'전날 아침 알림'),"
     "ok(/달력 파일로 저장했습니다/.test(toast()),'알림')].join(' · ')")
step("C 다시 내보내도 번호(UID)가 같음 · 업무 하나만 고르면 그 업무 것만", "const u1=evs(window.__ics).map(e=>e.UID).filter(u=>/wn-799[78]-/.test(u)).sort().join();dl.length=0;app.schedExportIcs();await W(300);const t2=await dl[0].b.text();"
     "const u2=evs(t2).map(e=>e.UID).filter(u=>/wn-799[78]-/.test(u)).sort().join();app._schedSet('wf',String(ID2));await W(400);dl.length=0;app.schedExportIcs();await W(300);const t3=await dl[0].b.text();const e3=evs(t3);"
     "return [ok(u1===u2&&u1.split(',').length===4,'번호 같음'),ok(e3.length===2&&e3.every(e=>/wn-7998-/.test(e.UID)),'고른 업무 것만 '+e3.length+'건: '+e3.map(e=>e.SUMMARY).join(' / '))].join(' · ')")
step("D 남은 마감이 없으면 파일 없이 알림", "const w=app.allData.workflows.find(x=>x.id===ID2);const keep=[w.deadline,w.checklist[1].deadline];w.deadline='';delete w.checklist[1].deadline;app.hideToast();window.__toasts.length=0;dl.length=0;app.schedExportIcs();await W(300);const t=toast();"
     "w.deadline=keep[0];w.checklist[1].deadline=keep[1];return [ok(dl.length===0,'파일 없음'),ok(/남은 마감이 없습니다/.test(t),'알림: '+t.slice(0,30))].join(' · ')", nocheck=True)
step("정리", "app.closeSchedule();app.hideToast();app._allowMassDelete=true;app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID&&w.id!==ID2);await app.saveDataImmediate();app.filterWorkflows();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps3.json', len(S))
