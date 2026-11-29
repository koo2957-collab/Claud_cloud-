# 받은 업무 파일 속 글이 「명령」으로 실행되지 않는지 시험 대본 → steps_inject.json
#   python mk_inject_test.py && STEPS=steps_inject.json node cdp3.mjs "<저장소>/index.html"
# 업무의 글 칸마다 <img onerror=…>를 넣고(제목·내용·단계·할 일·업무팁 세 칸·처리결과·요약·서식 이름·건너뛴 까닭·건너뛰기 버튼 이름·
#   여러 번 하는 일 기록·내 이름·소속) 화면을 차례로 열어, 하나라도 실행되면 ✗ (실행된 칸 이름이 나옴).
# 새 화면·새 글 칸을 만들면 여기 N에 칸을 더하고 화면을 여는 단계를 더할 것. 2026-11-29: 「건너뛴 까닭」이 편집 화면 두 곳에서 실행되던 것을 이 시험으로 찾음
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);const NL=String.fromCharCode(10);"
     "window.__xss=window.__xss||[];window.__x=t=>window.__xss.push(t);"
     "const N=['제목','내용','단계','단계 업무팁','주의','근거','할 일','업무팁','처리결과','요약','서식 이름','건너뛴 할 일','건너뛴 까닭','여러 번 하는 일','기록','내 이름','소속','건너뛰기 버튼','건너뛴 까닭(버튼)'];"
     "const X=t=>'<img src=x onerror=__x('+N.indexOf(t)+')>';const R=()=>{const a=[...new Set(window.__xss)].map(i=>N[i]);return a.length?'✗ 실행됨: '+a.join(', '):'✓ 실행 안 됨'};const ID=7990;"
     "app.checkBackupReminder=()=>{};")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split(NL)[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, 'nocheck': True, **kw})

step("메인 화면", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();"
     "const mk=(t,i,o={})=>{const it=Object.assign({text:t,indent:i,completed:false},o);app.ensureChecklistItemId(it);return it};"
     "const d=localDateStr(new Date(Date.now()+2*864e5));"
     "app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);"
     "app.allData.workflows.unshift({id:ID,type:'manual',title:'제목'+X('제목'),content:'내용'+X('내용'),deadline:d,createdAt:new Date().toISOString(),"
     "checklist:[mk('단계'+X('단계'),0,{tip:{type:'text',content:'단계팁'+X('단계 업무팁')+NL+'⚠ 주의'+X('주의')+NL+'근거: '+X('근거'),saved:true}}),"
     "mk('할일'+X('할 일'),1,{deadline:d,tip:{type:'text',content:'□ 팁'+X('업무팁'),saved:true},result:{text:'결과'+X('처리결과'),summary:'요약'+X('요약')},formats:[{name:'서식'+X('서식 이름'),id:'f1'}],"
     "branchActions:[{id:'b1',label:'버튼'+X('건너뛰기 버튼'),skipIds:[]}]}),"
     "mk('건너뜀'+X('건너뛴 할 일'),1,{skipped:true,skipManual:true,skipReason:'해당 없음 · '+X('건너뛴 까닭')}),"
     "mk('버튼으로 건너뜀',1,{skipped:true,skipReason:'버튼'+X('건너뛴 까닭(버튼)')+' (할일)'}),"
     "mk('둘째'+X('여러 번 하는 일'),1,{repeat:true,logs:[{id:'l1',date:d,text:'기록'+X('기록'),at:Date.now()}],completed:true,completedAt:new Date().toISOString()})]});"
     "localStorage.setItem('collabMyName','이름'+X('내 이름'));localStorage.setItem('collabMyDept','소속'+X('소속'));"
     "await app.saveDataImmediate();app.filterWorkflows();await W(900);return R()")
step("검색 「찾은 곳」(업무팁·처리결과·기록·까닭·서식 이름이 카드에 그려짐)", "const i=$('mainSearchInput');const go=async t=>{i.value=t;i.dispatchEvent(new Event('input',{bubbles:true}));await W(600)};await go('onerror');const n=document.querySelectorAll('.wf-hit').length;"
     "app.setViewMode('list');await W(500);app.setViewMode('grid');await W(400);await go('');return (n?'찾은 곳 '+n+'줄 · ':'✗ 찾은 곳이 안 그려짐 · ')+R()")
step("마감 알림·알림센터", "app.checkDeadlineNotifications({startup:true});await W(700);app.toggleNotifyCenter?.();await W(500);const r=R();app.toggleNotifyCenter?.();app.hideDeadlineBanner?.();document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));return r")
step("일하는 화면·업무 절차 패널", "app.focusWorkflow(ID);await W(1500);return R()")
step("길잡이", "await app.showChecklistHelp(ID,1);await W(900);const r=R();document.querySelectorAll('.modal.show').forEach(m=>{const b=m.querySelector('.close-btn');b&&b.click()});return r")
step("항목 창", "app.openChecklistItemModal?.(ID,1);await W(900);const r=R();app.closeChecklistItemModal?.();return r")
step("진행상황 출력(체크리스트·보고서)", "await app.openProgressReport(ID);await W(1200);document.querySelector('.pr-tabs [data-tab=report]')?.click();await W(900);const r=R();app.closeProgressReport?.();return r")
step("체크리스트 편집", "app.enterFocusEditMode();await W(900);const r=R();app._discardFocusEdit?.();app.exitFocusEditMode?.();await W(400);return r")
step("일정", "app.openSchedule();await W(900);const r=R();app.closeSchedule();return r")
step("업무 분담 창", "app.openCollabModal?.(ID);await W(900);const r=R();document.getElementById('collabModal')?.remove();app.restoreBodyScroll?.();return r")
step("업무 관리·휴지통", "app.exitFocusMode();await W(500);app.openWorkflowManager();await W(900);app.wfmSetTab('all');await W(500);app.closeModal('workflowManagerModal');app.deleteWorkflow?.(ID);await W(500);app.openTrashModal();await W(700);const r=R();app.closeModal('trashModal');return r")
step("정리", "app.hideToast?.();app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);localStorage.removeItem('collabMyName');localStorage.removeItem('collabMyDept');await app.saveDataImmediate();app.filterWorkflows();return '끝 — '+R()")

json.dump(S, open(os.path.join(here, 'steps_inject.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps_inject.json', len(S))
