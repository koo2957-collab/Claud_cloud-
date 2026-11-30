# 화면 둘러보기 촬영 대본 → steps_tour.json (시험이 아니라 「고치기 전·후」 사진용)
#   python mk_tour.py && STEPS=steps_tour.json CDP_PORT=auto node cdp3.mjs "<저장소>/index.html"   → tools/tour_NN_이름.png
#   겉모습을 한꺼번에 바꿀 때(아이콘·글자 크기·색) 먼저 찍어 두고, 고친 뒤 다시 찍어 나란히 비교한다. 연습 업무 사용.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);app.checkBackupReminder=()=>{};"
     "const cl=async()=>{try{app.hideDeadlineBanner?.();$('dbBackdrop')?.remove();app.closeSchedule?.();app.closeProgressReport?.();$('collabModal')?.remove();app.closeDuplicateModal?.();app.closeRecurDialog?.();"
     "$('cimOverlay')&&app.closeChecklistItemModal?.();document.querySelectorAll('.modal.show').forEach(m=>{const b=m.querySelector('.close-btn');if(m.id)try{app.closeModal(m.id)}catch(e){};m.classList.remove('show')});"
     "app.closeAllDropdowns?.();if($('notifyCenterPanel')?.classList.contains('show'))app.toggleNotifyCenter();app.hideToast();app.restoreBodyScroll?.();document.body.style.position='';document.body.style.overflow='';document.body.style.top='';}catch(e){}await W(250)};"
     "const rf=()=>(app.allData.workflows.find(x=>/월간/.test(x.title)&&x.isReference&&!x.isDeleted)||{}).id;const pw=()=>app.allData.workflows.find(x=>/소모품/.test(x.title)&&!x.isReference&&!x.isDeleted);const idx=()=>pw().checklist.findIndex(x=>x.indent>0);")
E = "return 'ok'}catch(e){return 'ERR '+e.message}})()"
S = []
n = [0]
def shot(name, js, fresh=True):
    n[0] += 1
    if fresh:
        S.append({'reload': 1})
        S.append({'label': '새로 고침 뒤 준비', 'nocheck': True, 'js': P + "$('welcomeModal')?.remove();await W(300);" + E})
    d = {'label': name, 'js': P + js + E, 'nocheck': True, 'shot': 'tour_%02d_%s.png' % (n[0], name)}
    S.append(d)
def run(label, js): S.append({'label': label, 'js': P + js + E, 'nocheck': True})

run('준비', "await cl();$('welcomeModal')?.remove();localStorage.setItem('welcomeShown','1');localStorage.setItem('deadlineNotifyMode','off');localStorage.setItem('authorInfoSet','1');localStorage.setItem('collabMyName','홍길동');localStorage.setItem('collabMyDept','예방과');localStorage.setItem('collabMyRank','소방위');localStorage.setItem('collabMyPhone','4521');localStorage.setItem('firstRunStartupPromptShown','1');await app.insertPracticeWorkflows();await W(2500);await cl();"
    "const w=pw();const i=idx();w.checklist[i].completed=true;w.checklist[i].completedAt=new Date().toISOString();w.checklist[i].result={text:'사업부서 요청서 접수 — 토너 20개·복사용지 30박스',summary:''};app.syncAllParentsFromSubItems?.(w);await app.saveDataImmediate();app.filterWorkflows();await W(600);")
shot('메인_카드', "await cl();app.setViewMode('grid');await W(700);")
shot('메인_목록형', "app.setViewMode('list');await W(700);", fresh=False)
shot('메인_새업무_메뉴', "app.setViewMode('grid');await W(600);document.querySelector('.sidebar-newwork-btn')?.parentElement.querySelectorAll('button')[1]?.click();await W(500);", fresh=False)
shot('켤때_마감알림', "await cl();localStorage.setItem('deadlineNotifyMode','daily');app.checkDeadlineNotifications({startup:true});await W(900);")
shot('알림센터', "await cl();localStorage.setItem('deadlineNotifyMode','off');app.toggleNotifyCenter();await W(600);")
shot('새업무_1이름', "await cl();app.openModal('manualModal');await W(900);")
shot('일하는화면', "await cl();app.focusWorkflow(pw().id);await W(1800);")
shot('일하는화면_오른쪽클릭', "const r=[...document.querySelectorAll('.item-title-text')][1];if(r){const b=r.getBoundingClientRect();r.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,clientX:b.x+40,clientY:b.y+8}));}await W(600);", fresh=False)
shot('항목창_처리결과', "document.body.click();await W(200);app.showChecklistItemModal(pw().id,idx(),'result');await W(1200);")
shot('항목창_업무팁', "app.closeChecklistItemModal?.();await W(300);app.showChecklistItemModal(pw().id,idx(),'tip');await W(1200);")
shot('항목창_서식', "app.closeChecklistItemModal?.();await W(300);app.showChecklistItemModal(pw().id,pw().checklist.findIndex(x=>(x.linkedDocs||[]).length||(x.formats||[]).length),'formats');await W(1200);")
shot('길잡이', "app.closeChecklistItemModal?.();await W(300);await app.showChecklistHelp(pw().id,idx()+1);await W(1200);")
shot('체크리스트_편집', "app.focusWorkflow(pw().id);await W(1500);app.enterFocusEditMode();await W(1100);")
shot('진행상황출력_체크리스트', "app.focusWorkflow(pw().id);await W(1500);await app.openProgressReport(pw().id);await W(1500);")
shot('진행상황출력_보고', "document.querySelector('.pr-tabs [data-tab=report]')?.click();await W(1200);", fresh=False)
shot('업무분담', "await cl();app.openCollabModal(pw().id);await W(1200);")
shot('일정', "await cl();app.exitFocusMode();await W(500);app.openSchedule();await W(1000);")
shot('업무관리', "await cl();app.openWorkflowManager();await W(1200);")
shot('자료실_법령', "await cl();await app.openLawLibrary();await W(1200);")
shot('자료실_서식', "await cl();await app.openDocumentRepo();await W(1200);")
for t, nm in [('general', '일반'), ('notify', '알림'), ('ai', 'AI'), ('backup', '백업'), ('storage', '저장공간'), ('about', '정보')]:
    shot('환경설정_' + nm, "await cl();app.openPreferences('%s');await W(900);" % t)
shot('휴지통', "await cl();app.openTrashModal();await W(900);")
shot('공유', "await cl();app.showShareModal();await W(900);")
shot('통계', "await cl();app.openStatsModal();await W(1000);")
run('레퍼런스 만들기', "await cl();const rid=await app.executeDuplicateWorkflow(app.allData.workflows.find(x=>/월간/.test(x.title)&&!x.isReference).id,{asReference:true,title:'[연습] 월간 업무 실적 보고 (레퍼런스)',silent:true});app.hideToast();")
shot('레퍼런스_화면', "await cl();app.focusWorkflow(rf());await W(1600);")
shot('복사하여시작', "app.duplicateWorkflow(rf());await W(800);", fresh=False)
shot('되풀이정하기', "app.closeDuplicateModal();await W(300);app.openRecurDialog(rf());await W(400);const s=$('recurEvery');s.value='month';s.dispatchEvent(new Event('change'));await W(300);", fresh=False)
shot('완료알림_토스트', "await cl();app.exitFocusMode();await W(400);app.showToast('success','✅','업무 1개 가져왔습니다');await W(300);")
shot('메인_카드_오른쪽클릭', "app.setViewMode('grid');await W(600);const c=document.getElementById('workflow-'+pw().id);const b=c.getBoundingClientRect();c.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:b.x+60,clientY:b.y+60}));await W(600);")
shot('자료실_파일_오른쪽클릭', "await app.openDocumentRepo();await W(1200);const r=[...document.querySelectorAll('#documentRepoModal [data-sel-key]')].find(x=>x.offsetParent&&!/^f/.test(x.dataset.selKey));if(r){const b=r.getBoundingClientRect();r.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:b.x+80,clientY:b.y+10}));}await W(600);")
shot('업무관리_폴더_오른쪽클릭', "app.openWorkflowManager();await W(1200);const r=[...document.querySelectorAll('#workflowManagerModal [data-sel-key]')].find(x=>x.offsetParent);if(r){const b=r.getBoundingClientRect();r.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:b.x+120,clientY:b.y+10}));}await W(600);")
shot('빈목록_처리완료', "const t=[...document.querySelectorAll('.filter-tab')].find(x=>/처리완료/.test(x.textContent));t&&t.click();await W(700);")
run('휴지통 준비', "const w=app.allData.workflows.find(x=>/월간/.test(x.title)&&!x.isReference&&!x.isDeleted);if(w){w.isDeleted=true;w.deletedAt=new Date().toISOString();await app.saveDataImmediate();}")
shot('휴지통_항목', "app.openTrashModal();await W(900);const r=document.querySelector('#trashModal [data-sel-key], #trashModal .trash-item');if(r){const b=r.getBoundingClientRect();r.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:b.x+120,clientY:b.y+12}));}await W(600);")
run('휴지통 되돌림', "const w=app.allData.workflows.find(x=>/월간/.test(x.title)&&!x.isReference&&x.isDeleted);if(w){w.isDeleted=false;delete w.deletedAt;await app.saveDataImmediate();app.filterWorkflows();}")
shot('다크_메인', "if(!document.documentElement.classList.contains('dark-mode'))app.toggleDarkMode();await W(900);")
shot('다크_일하는화면', "app.focusWorkflow(pw().id);await W(1800);", fresh=False)
run('정리', "if(document.documentElement.classList.contains('dark-mode'))app.toggleDarkMode();app.exitFocusMode();await W(300);")

json.dump(S, open(os.path.join(here, 'steps_tour.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps_tour.json', len(S), '장면', n[0])
