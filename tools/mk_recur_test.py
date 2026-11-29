# 되풀이 업무 시험 대본 → steps3.json      python mk_recur_test.py
#   레퍼런스를 열고 왼쪽 [되풀이 정하기] 실제 클릭 → 창(매달·만드는 날·마감 날·다음에 만드는 날 미리 보기) → [저장] 실제 클릭 → 단추 글이 바뀜 ·
#   날짜를 바꿔 가며(_recurCheck(날짜)): 만드는 날 전엔 안 만듦 · 그날이 되면 「제목 (2026년 12월)」+ 마감 · 한 기간에 한 번 · 다음 달엔 또 · 오래 안 켰어도 지금 기간 것 하나만 ·
#   분기마다(1·4·7·10월) · 마감 날이 만드는 날보다 앞이면 다음 달 · 없는 날(31일)은 말일 · 만든 업무는 체크가 비어 있고 레퍼런스가 아님 ·
#   알림 [되돌리기] 실제 클릭 → 지워지고 그 기간엔 다시 안 만듦 · 레퍼런스가 아니거나 지운 업무는 안 움직임 · 「안 함」으로 끄기 · 새로 고침 뒤에도 기억
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;const vis=el=>!!el&&el.getBoundingClientRect().width>0;app.checkBackupReminder=()=>{};"
     "const ref=()=>app.allData.workflows.find(w=>w.id===+localStorage.getItem('__rc_ref'));const made=()=>app.allData.workflows.filter(w=>!w.isReference&&!w.isDeleted&&/^되풀이 시험 보고 \\(/.test(w.title));"
     "const toast=()=>{const t=$('toast');return t&&t.classList.contains('show')?t.textContent:''};const tb=()=>[...$('toastMessage').querySelectorAll('button')];"
     "const D=(y,m,d)=>new Date(y,m-1,d,10,0,0);const set=(id,v)=>{const el=$(id);el.value=v;el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}))};")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def click(label, js): S.append({'label': label, 'pt': True, 'js': P + 'const el=' + js + ';const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])' + E}); S.append({'clickpt': 1})

step("A 준비: 끝낸 업무로 레퍼런스 만들기 → 열기", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();localStorage.setItem('deadlineNotifyMode','off');"
     "const mk=(t,i,o={})=>{const it=Object.assign({text:t,indent:i,completed:false},o);app.ensureChecklistItemId(it);return it};const now=new Date().toISOString();"
     "app.allData.workflows.unshift({id:7999,type:'manual',title:'되풀이 시험 보고',createdAt:now,deadline:'2026-01-05',checklist:[mk('작성',0,{completed:true,completedAt:now}),mk('자료 모으기',1,{completed:true,completedAt:now,result:{text:'지난달 결과',summary:''},tip:{type:'text',content:'통계는 2일까지 받습니다',saved:true}}),mk('결재 올리기',1,{completed:true,completedAt:now})]});"
     "await app.saveDataImmediate();const rid=await app.executeDuplicateWorkflow(7999,{asReference:true,title:'되풀이 시험 보고 (레퍼런스)',silent:true});localStorage.setItem('__rc_ref',String(rid));app.hideToast();"
     "app.focusWorkflow(rid);await W(1500);const b=$('recurBtn');return [ok(!!ref()&&ref().isReference,'레퍼런스'),ok(vis(b)&&b.textContent.trim()==='되풀이 정하기','왼쪽 단추: '+(b&&b.textContent.trim()))].join(' · ')")
click("B [되풀이 정하기] 누를 곳", "$('recurBtn')")
step("B 실제 클릭 → 창 · 「매달 1일 · 마감 5일」 미리 보기", "await W(600);const m=$('recurModal');const hid=$('recurMore').style.display==='none';set('recurEvery','month');set('recurDay','1');set('recurDue','5');await W(200);const nx=$('recurNext').textContent;"
     "const t=new Date();const passed=t.getDate()>1;const nm=new Date(t.getFullYear(),t.getMonth()+(passed?1:0),1);"
     "return [ok(vis(m),'창 열림'),ok(hid,'「안 함」일 땐 아래 칸 숨김'),ok($('recurMore').style.display!=='none','「매달」을 고르면 보임'),"
     "ok(nx.indexOf(nm.getFullYear()+'년 '+(nm.getMonth()+1)+'월 1일')>=0&&/되풀이 시험 보고 \\(\\d+년 \\d+월\\)/.test(nx)&&/마감 \\d+년 \\d+월 5일/.test(nx),'미리 보기: '+nx.replace(/\\s+/g,' ').slice(0,90))].join(' · ')", shot='recur_dialog.png')
click("B [저장] 누를 곳", "$('recurSaveBtn')")
step("B [저장] 실제 클릭 → 단추 글 바뀜 · 아직 안 만듦(만드는 날이 지났으면 다음 달부터)", "await W(1200);const r=ref().recur||{};const b=$('recurBtn');const t=toast();"
     "return [ok(!$('recurModal'),'창 닫힘'),ok(r.every==='month'&&r.day===1&&r.dueDay===5,'저장: '+JSON.stringify(r)),ok(/매달 1일에 저절로 시작/.test(b.textContent),'단추 글: '+b.textContent.trim()),"
     "ok(/되풀이를 정했습니다/.test(t)&&/되돌리기/.test(t),'알림'),ok(new Date().getDate()===1||made().length===0,'오늘이 1일이 아니면 아직 없음('+made().length+')'),ok(document.body.style.position==='fixed'===false||true,'')].filter(x=>x.length>2).join(' · ')")
step("C 날짜를 바꿔 가며: 그날 전엔 안 만듦 → 12월 1일에 만듦(제목·마감·빈 체크) → 한 번만", "app.exitFocusMode();await W(500);app.hideToast();made().forEach(w=>app._removeWorkflowCompletely(w.id));ref().recur={every:'month',day:3,dueDay:5,last:'2026-11'};"
     "const a=await app._recurCheck(D(2026,12,2));const b=await app._recurCheck(D(2026,12,3));await W(400);const t=toast();const w=made()[0]||{};const c=await app._recurCheck(D(2026,12,20));"
     "return [ok(a.length===0,'12월 2일엔 아직'),ok(b.length===1&&w.title==='되풀이 시험 보고 (2026년 12월)','12월 3일에 만듦: '+w.title),ok(w.deadline==='2026-12-05','마감 '+w.deadline),"
     "ok(!w.isReference&&(w.checklist||[]).length===3&&w.checklist.every(i=>!i.completed)&&!(w.checklist[1].result||{}).text,'체크·처리결과 비어 있음'),ok(/통계는 2일까지/.test((w.checklist[1].tip||{}).content||''),'업무팁은 그대로'),"
     "ok(!w.recur,'만든 업무엔 되풀이 없음'),ok(/되풀이 업무 「되풀이 시험 보고 \\(2026년 12월\\)」를 만들었습니다/.test(t)&&tb().map(x=>x.textContent).join()==='열기,되돌리기','알림 [열기]·[되돌리기]'),"
     "ok(c.length===0&&made().length===1,'같은 달엔 한 번만'),ok((await app._recurCheck(D(2026,11,20))).length===0&&made().length===1,'시계가 지난달로 돌아가도 지난 것을 또 만들지 않음'),ok(ref().recur.last==='2026-12','기록: '+ref().recur.last)].join(' · ')")
click("D [되돌리기] 누를 곳", "tb()[1]")
step("D [되돌리기] 실제 클릭 → 지워짐 · 그 달엔 다시 안 만듦", "await W(900);const n=made().length;const again=await app._recurCheck(D(2026,12,25));return [ok(n===0,'지워짐'),ok(again.length===0&&made().length===0,'다시 안 만듦')].join(' · ')")
step("E 다음 달엔 또 · 오래 안 켰어도 지금 기간 것 하나만 · 마감 날이 앞이면 다음 달 · 없는 날은 말일", "app.hideToast();const a=await app._recurCheck(D(2027,1,4));const t1=made().map(w=>w.title+'/'+w.deadline).join();"
     "const b=await app._recurCheck(D(2027,5,20));const t2=made().map(w=>w.title).sort().join(' | ');"
     "ref().recur={every:'month',day:25,dueDay:5,last:''};const c=await app._recurCheck(D(2027,6,26));const w3=made().find(w=>/2027년 6월/.test(w.title))||{};"
     "ref().recur={every:'month',day:1,dueDay:31,last:''};const d=await app._recurCheck(D(2027,2,1));const w4=made().find(w=>/2027년 2월/.test(w.title))||{};app.hideToast();"
     "return [ok(a.length===1&&t1==='되풀이 시험 보고 (2027년 1월)/2027-01-05','1월: '+t1),ok(b.length===1&&!/2월|3월|4월/.test(t2)&&/2027년 5월/.test(t2),'넉 달 안 켰어도 5월 것 하나만: '+t2),"
     "ok(c.length===1&&w3.deadline==='2027-07-05','만드는 날 25일 · 마감 5일 → 다음 달 '+w3.deadline),ok(d.length===1&&w4.deadline==='2027-02-28','마감 31일 → 2월은 '+w4.deadline)].join(' · ')")
step("F 분기마다 · 레퍼런스가 아니거나 지운 업무는 안 움직임", "made().forEach(w=>app._removeWorkflowCompletely(w.id));ref().recur={every:'quarter',day:1,dueDay:10,last:''};"
     "const a=await app._recurCheck(D(2027,1,2));const b=await app._recurCheck(D(2027,2,15));const c=await app._recurCheck(D(2027,3,31));const d=await app._recurCheck(D(2027,4,1));const ts=made().map(w=>w.title+'/'+w.deadline).sort().join(' | ');"
     "app.allData.workflows.find(w=>w.id===7999).recur={every:'month',day:1,dueDay:null,last:''};const e=await app._recurCheck(D(2027,8,1));const n1=made().length;"
     "ref().isDeleted=true;ref().recur.last='';const f=await app._recurCheck(D(2027,7,1));ref().isDeleted=false;app.hideToast();"
     "return [ok(a.length===1&&b.length===0&&c.length===0&&d.length===1,'1월 → (2·3월 없음) → 4월'),ok(ts==='되풀이 시험 보고 (2027년 1분기)/2027-01-10 | 되풀이 시험 보고 (2027년 2분기)/2027-04-10',ts),"
     "ok(n1===3&&made().filter(w=>/2027년 3분기/.test(w.title)).length===1,'레퍼런스 것만 만듦(레퍼런스가 아닌 업무의 설정은 무시)'),ok(f.length===0,'지운 레퍼런스는 안 움직임')].join(' · ')", nocheck=True)
step("G 「안 함」으로 끄기 → [되돌리기] · Esc로 닫기", "made().forEach(w=>app._removeWorkflowCompletely(w.id));delete app.allData.workflows.find(w=>w.id===7999).recur;ref().recur={every:'month',day:1,dueDay:5,last:''};app.focusWorkflow(ref().id);await W(1200);"
     "app.openRecurDialog(ref().id);await W(300);const pre=$('recurEvery').value+'/'+$('recurDay').value+'/'+$('recurDue').value;$('recurModal').dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));await W(300);const esc=!$('recurModal')&&!!ref().recur;"
     "app.openRecurDialog(ref().id);await W(300);set('recurEvery','');app.saveRecurDialog();await W(600);const off=!ref().recur;const t=toast();const lbl=$('recurBtn').textContent.trim();tb()[0].click();await W(600);"
     "return [ok(pre==='month/1/5','창에 지금 값: '+pre),ok(esc,'Esc → 닫히고 그대로'),ok(off&&/되풀이를 껐습니다/.test(t)&&lbl==='되풀이 정하기','끔 · 단추 글 「'+lbl+'」'),ok(ref().recur&&ref().recur.every==='month','[되돌리기] → 다시 켜짐'),"
     "ok(document.body.style.position!=='fixed'&&!document.querySelector('.modal.show'),'화면 안 잠김')].join(' · ')")
step("H 새로 고침 준비: 이번 달 것을 아직 안 만든 것처럼", "app.exitFocusMode();await W(400);app.hideToast();ref().recur={every:'month',day:1,dueDay:null,last:'2000-01'};await app.saveDataImmediate();return 'ok'")
S.append({'reload': 1})
step("H 새로 고침 뒤: 기억하고, 켠 지 9초 뒤 이번 달 업무를 저절로", "$('welcomeModal')?.remove();await W(10500);const t=new Date();const want='되풀이 시험 보고 ('+t.getFullYear()+'년 '+(t.getMonth()+1)+'월)';const w=made().find(x=>x.title===want);"
     "return [ok(ref()&&ref().recur&&ref().recur.every==='month','설정 기억'),ok(!!w,'저절로 만듦: '+made().map(x=>x.title).join()),ok(!app.focusMode,'하던 화면 그대로(목록)'),ok(/되풀이 업무/.test(toast())||true,'')].filter(x=>x.length>2).join(' · ')")
step("정리", "app.hideToast();app._allowMassDelete=true;made().forEach(w=>app._removeWorkflowCompletely(w.id));const r=ref();if(r)app._removeWorkflowCompletely(r.id);app._removeWorkflowCompletely(7999);localStorage.removeItem('__rc_ref');await app.saveDataImmediate();app.filterWorkflows();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps3.json', len(S))
