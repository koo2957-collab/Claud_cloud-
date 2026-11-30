# 선 아이콘 통일 시험 대본 → steps3.json      python mk_noemoji_test.py
#   화면 20여 곳(메인·메뉴·일하는 화면·항목 창·길잡이·편집·출력·분담·일정·업무 관리·자료실·환경설정·휴지통·공유·통계·레퍼런스·복사하여 시작·되풀이·알림)을
#   차례로 열어, 화면에 보이는 글에 색 이모지가 남아 있으면 ✗(어느 화면의 어떤 글인지 나옴).
#   · 선 아이콘(<i class="wi wi-이름">)이 실제로 그려지는지(마스크 그림이 있는지·크기) · 메뉴 글·알림 글의 이모지가 아이콘으로 바뀌는지(wnIco)
#   · 글자 크기 가짓수(rem)가 정한 단계 20가지 안인지(파일 글을 직접 셈)
#   새 화면을 만들 때 이모지를 쓰면 여기서 걸림 — 처음부터 <i class="wi wi-이름"></i>를 쓸 것. 사용자가 적은 글(업무 제목·업무팁)의 이모지는 그대로 둠(연습 업무엔 없음)
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
EMO = '✅❌📁📂📌📍📋📄🗑📚💡✨🎉📩📨🔒👁📝📭📦📎📊🏁⚡🚀⏳💬🖨🔍🤝📇💾⏰🔗⭐🤖🔄🔁📅📆🔔🗂🖼🔴🟠🟡🟢🔹⚪'
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);app.checkBackupReminder=()=>{};"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;const RX=/[" + EMO + "]/u;"
     "const scan=()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const el=n.parentElement;if(!el||!RX.test(n.nodeValue))continue;"
     "if(el.closest('script,style,textarea,select,[contenteditable=true]'))continue;const r=el.getBoundingClientRect();if(r.width<1||r.height<1)continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none')continue;"
     "out.push(n.nodeValue.trim().slice(0,30))}return [...new Set(out)]};"
     "const em=()=>JSON.parse(localStorage.getItem('__em')||'[]');const see=name=>{const f=scan();if(f.length)localStorage.setItem('__em',JSON.stringify(em().concat([name+': '+f.join(' / ')])));return f.length?'✗ '+name+' — '+f.join(' / '):'✓ '+name};"
     "const pw=()=>app.allData.workflows.find(x=>/소모품/.test(x.title)&&!x.isReference&&!x.isDeleted);const idx=()=>pw().checklist.findIndex(x=>x.indent>0);"
     "const rc=(el,dx=60,dy=12)=>{if(!el)return;const b=el.getBoundingClientRect();el.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true,clientX:b.x+dx,clientY:b.y+dy}))};")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, 'nocheck': True, **kw})
def fresh():
    S.append({'reload': 1})
    S.append({'label': '새로 고침 뒤 준비', 'nocheck': True, 'js': P + "$('welcomeModal')?.remove();await W(300);return 'ok'" + E})

step("준비", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();localStorage.setItem('welcomeShown','1');localStorage.setItem('deadlineNotifyMode','off');localStorage.setItem('authorInfoSet','1');"
     "localStorage.setItem('collabMyName','홍길동');localStorage.setItem('collabMyDept','예방과');localStorage.setItem('collabMyRank','소방위');await app.insertPracticeWorkflows();await W(2500);app.hideToast();localStorage.removeItem('__em');return 'ok'")
step("메인(카드·목록형) · 카드 오른쪽 클릭 메뉴", "const a=see('메인 카드');app.setViewMode('list');await W(600);const b=see('메인 목록형');app.setViewMode('grid');await W(600);rc($('workflow-'+pw().id),60,60);await W(500);const m=$('fbCtxMenu');"
     "const ic=m?m.querySelectorAll('i.wi').length:0;const c=see('카드 메뉴');return [a,b,c,ok(ic>=5,'메뉴 글의 이모지가 선 아이콘으로('+ic+'개)')].join(' · ')")
fresh()
step("켤 때 마감 알림 · 알림센터 · 새 업무 창", "localStorage.setItem('deadlineNotifyMode','daily');app.checkDeadlineNotifications({startup:true});await W(800);const a=see('마감 알림');localStorage.setItem('deadlineNotifyMode','off');app.hideDeadlineBanner?.();$('dbBackdrop')?.remove();"
     "app.toggleNotifyCenter();await W(500);const b=see('알림센터');app.toggleNotifyCenter();app.openModal('manualModal');await W(800);const c=see('새 업무 창');return [a,b,c].join(' · ')")
fresh()
step("일하는 화면 · 줄 오른쪽 클릭 메뉴", "app.focusWorkflow(pw().id);await W(1600);const a=see('일하는 화면');rc([...document.querySelectorAll('.item-title-text')][1],40,8);await W(500);const b=see('체크리스트 줄 메뉴');return [a,b].join(' · ')")
fresh()
step("항목 창(처리결과·업무팁·서식) · 길잡이", "app.focusWorkflow(pw().id);await W(1400);const r=[];for(const t of ['result','tip','formats']){app.showChecklistItemModal(pw().id,idx(),t);await W(900);r.push(see('항목 창 '+t));app.closeChecklistItemModal?.();await W(300)}"
     "await app.showChecklistHelp(pw().id,idx()+1);await W(1000);r.push(see('길잡이'));return r.join(' · ')")
fresh()
step("체크리스트 편집 · 진행상황 출력", "app.focusWorkflow(pw().id);await W(1400);app.enterFocusEditMode();await W(900);const a=see('체크리스트 편집');app._discardFocusEdit?.();app.cancelFocusEditMode?.();await W(500);"
     "await app.openProgressReport(pw().id);await W(1300);const b=see('출력 체크리스트');document.querySelector('.pr-tabs [data-tab=report]')?.click();await W(900);const c=see('출력 보고');return [a,b,c].join(' · ')")
fresh()
step("업무 분담 · 일정 · 업무 관리(폴더 메뉴)", "app.openCollabModal(pw().id);await W(1000);const a=see('업무 분담');$('collabModal')?.remove();app.restoreBodyScroll?.();app.openSchedule();await W(800);const b=see('일정');app.closeSchedule();"
     "app.openWorkflowManager();await W(1000);const c=see('업무 관리');rc([...document.querySelectorAll('#workflowManagerModal [data-sel-key]')].find(x=>x.offsetParent),120,10);await W(500);const d=see('업무 관리 메뉴');return [a,b,c,d].join(' · ')")
fresh()
step("자료실(법령·서식, 파일 메뉴)", "await app.openLawLibrary();await W(1000);const a=see('자료실 법령');await app.switchLibrary('repo');await W(1000);const b=see('자료실 서식');"
     "rc([...document.querySelectorAll('#documentRepoModal [data-sel-key]')].find(x=>x.offsetParent&&!/^f/.test(x.dataset.selKey)),80,10);await W(500);const c=see('자료실 파일 메뉴');return [a,b,c].join(' · ')")
fresh()
step("환경설정 여섯 칸", "const r=[];for(const t of ['general','notify','ai','backup','storage','about']){app.openPreferences(t);await W(700);r.push(see('환경설정 '+t))}return r.join(' · ')")
fresh()
step("휴지통 · 공유 · 통계", "const w=app.allData.workflows.find(x=>/월간/.test(x.title)&&!x.isReference);w.isDeleted=true;w.deletedAt=new Date().toISOString();app.openTrashModal();await W(800);const a=see('휴지통');"
     "rc(document.querySelector('#trashModal [data-sel-key], #trashModal .trash-item'),120,12);await W(400);const a2=see('휴지통 메뉴');w.isDeleted=false;delete w.deletedAt;app.closeModal('trashModal');$('fbCtxMenu')&&($('fbCtxMenu').style.display='none');"
     "app.showShareModal();await W(800);const b=see('공유');document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));app.openStatsModal();await W(800);const c=see('통계');return [a,a2,b,c].join(' · ')")
fresh()
step("레퍼런스 화면 · 복사하여 시작 · 되풀이 정하기", "const rid=await app.executeDuplicateWorkflow(app.allData.workflows.find(x=>/월간/.test(x.title)&&!x.isReference).id,{asReference:true,title:'[연습] 월간 보고 (레퍼런스)',silent:true});app.hideToast();window.__rid=rid;"
     "app.focusWorkflow(rid);await W(1400);const a=see('레퍼런스 화면');app.duplicateWorkflow(rid);await W(600);const b=see('복사하여 시작');app.closeDuplicateModal();app.openRecurDialog(rid);await W(400);const c=see('되풀이 정하기');app.closeRecurDialog();"
     "app.exitFocusMode();await W(300);app._removeWorkflowCompletely(rid);return [a,b,c].join(' · ')")
step("알림 글·작은 표시의 이모지 → 선 아이콘 · 아이콘이 실제로 그려짐", "app.showToast('success','✅','📁 폴더로 옮겼습니다 · ⚠️ 확인');await W(300);const tm=$('toastMessage');const n=tm.querySelectorAll('i.wi').length;const txt=tm.textContent;"
     "const i=tm.querySelector('i.wi');const cs=i?getComputedStyle(i):null;const mask=cs?(cs.webkitMaskImage||cs.maskImage||''):'';const r=i?i.getBoundingClientRect():{width:0};"
     "const h=wnIco('🔴 늦음 🟢 여유 <b>📌</b>');app.hideToast();"
     "return [ok(n===2&&!/[📁⚠]/u.test(txt),'알림 글: 아이콘 '+n+'개 · 글 「'+txt.trim()+'」'),ok(/^url\\(/.test(mask)&&r.width>8,'마스크 그림 있음 · 너비 '+Math.round(r.width)+'px'),"
     "ok(/wd wd-red/.test(h)&&/wd wd-green/.test(h)&&/wi wi-pin/.test(h),'색 점·압정 바뀜'),ok(wnIco('<b>글</b> &amp; 그냥 글')==='<b>글</b> &amp; 그냥 글','이모지가 없으면 그대로')].join(' · ')")
step("모든 화면 모음", "const L=em();localStorage.removeItem('__em');return L.length?'✗ 색 이모지가 남은 화면 '+L.length+'곳: '+L.join(' ‖ '):'✓ 둘러본 화면 40여 곳에 색 이모지 없음'")

src = open(os.path.join(here, '..', 'index.html'), encoding='utf-8').read()
kinds = sorted(set(re.findall(r'font-size:\s*([0-9.]+)rem', src)), key=float)
SCALE = ['0.62', '0.66', '0.7', '0.74', '0.78', '0.82', '0.86', '0.9', '0.95', '1', '1.05', '1.1', '1.2', '1.3', '1.5', '1.8', '2', '2.5', '3', '4']
extra = [k for k in kinds if k not in SCALE]
S.append({'label': '글자 크기 단계(파일 글을 셈)', 'nocheck': True, 'js': "(()=>" + json.dumps(('✓ ' if not extra else '✗ ') + ('rem 글자 크기 %d가지 — 모두 정한 단계 안' % len(kinds) if not extra else '정한 단계 밖의 글자 크기: ' + ', '.join(extra) + 'rem — 0.62·0.66·0.7·0.74·0.78·0.82·0.86·0.9·0.95·1… 가운데서 고를 것'), ensure_ascii=False) + ")()"})
step("정리", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));app.hideToast();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps3.json', len(S))
