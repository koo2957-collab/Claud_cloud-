# 메뉴·자료실 정리 시험 대본 → steps3.json      python mk_menu_test.py [ai]
#   배포판(index.html): 위 메뉴에 「문서 관리 ▾」 없음(만든 공문·보고서가 없을 때) · 예전에 만든 공문이 있으면 보임
#   AI 허용판(ai, `ai_test .html`): 「문서 관리 ▾」 보임
#   위 메뉴 「자료실」 하나(법령·매뉴얼·서식·문서함 단추 없음) · 실제 클릭: 자료실 → 법령·매뉴얼 → 창 머리 단추로 서식·문서함(앞 창 닫힘·전체화면 이어짐) → 닫고 다시 열면 마지막에 본 쪽
#   서식·문서함 기본 폴더에 「매뉴얼」·「법령자료」 없음 · 예전 판이 만든 그 폴더는 비어 있을 때만 치움(파일·하위 폴더가 있거나 이름을 바꿨으면 그대로)
#   색 약속: 오른쪽 패널 머리·패널 여는 단추는 남색(보라 아님) · 건너뛴 까닭 글자는 일하는 화면·편집 화면 모두 보라(빨강 아님)
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
AI = 'ai' in sys.argv[1:]
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;const vis=el=>!!el&&el.getBoundingClientRect().width>0;app.checkBackupReminder=()=>{};"
     "const nav=()=>[...document.querySelectorAll('header button, .header button')].filter(vis).map(b=>b.textContent.trim().replace(/[ \\n]+/g,' ')).filter(t=>t&&t.length<12);"
     "const names=()=>app._getDocumentRepoFolders().map(f=>f.name);")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def click(label, js): S.append({'label': label, 'pt': True, 'js': P + 'const el=' + js + ';const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])' + E}); S.append({'clickpt': 1})

step("A 준비", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();localStorage.setItem('deadlineNotifyMode','off');await W(300);return '위 메뉴: '+nav().join(' | ')")
if AI:
    step("B AI 허용판: 「문서 관리 ▾」 보임", "return [ok(typeof NET_LOCKED!=='undefined'&&!NET_LOCKED,'AI 허용판'),ok(vis($('toolsMenuWrap')),'「문서 관리」 보임')].join(' · ')")
else:
    step("B 배포판: 「문서 관리 ▾」 없음 · 다른 메뉴는 그대로", "const n=nav();return [ok(NET_LOCKED,'배포판'),ok(!vis($('toolsMenuWrap'))&&!n.some(t=>/문서 관리/.test(t)),'「문서 관리」 없음'),"
         "ok(['업무 관리','일정','자료실','공유','휴지통','설정'].every(k=>n.some(t=>t.indexOf(k)>=0)),'나머지 메뉴 그대로: '+n.join(' | '))].join(' · ')", shot='menu_nav.png')
    step("B 예전에 만든 공문·보고서가 있으면 보임 · 없어지면 다시 숨김", "const mk=(x)=>Object.assign({id:Date.now()+Math.floor(Math.random()*999),title:'메뉴 시험',checklist:[],createdAt:new Date().toISOString()},x);"
         "const a=mk({type:'manual',documents:[{type:'plan',title:'예전 공문',content:'내용'}]});app.allData.workflows.push(a);app._syncToolsMenu();const v1=vis($('toolsMenuWrap'));"
         "app.allData.workflows=app.allData.workflows.filter(w=>w!==a);app._syncToolsMenu();const v2=vis($('toolsMenuWrap'));"
         "const r=mk({type:'report',title:'주간 보고서'});app.allData.workflows.push(r);app._syncToolsMenu();const v3=vis($('toolsMenuWrap'));"
         "app.allData.workflows=app.allData.workflows.filter(w=>w!==r);app._syncToolsMenu();"
         "return [ok(v1,'공문이 있으면 보임'),ok(!v2,'없으면 숨김'),ok(v3,'보고서가 있으면 보임'),ok(!vis($('toolsMenuWrap')),'다시 숨김')].join(' · ')", nocheck=True)
step("E 위 메뉴: 「자료실」 하나", "const n=nav();localStorage.removeItem('libLast');return [ok(n.includes('자료실'),'「자료실」 있음'),ok(!n.includes('법령·매뉴얼')&&!n.includes('서식·문서함'),'따로 있던 단추 둘 없음: '+n.join(' | '))].join(' · ')")
click("E [자료실] 누를 곳", "$('lawLibraryHeaderBtn')")
step("E [자료실] 실제 클릭 → 법령·매뉴얼(처음)", "await W(1200);const m=$('lawLibraryModal');const sw=[...m.querySelectorAll('.lib-switch button')];"
     "return [ok(m.classList.contains('show')&&!$('documentRepoModal').classList.contains('show'),'법령·매뉴얼 창'),ok(m.querySelector('h2').textContent==='자료실','제목 「자료실」'),"
     "ok(sw.length===2&&sw[0].classList.contains('on')&&sw[0].textContent==='법령·매뉴얼'&&!sw[1].classList.contains('on'),'묶음 단추: '+sw.map(b=>b.textContent+(b.classList.contains('on')?'●':'')).join(' / '))].join(' · ')", shot='menu_lib.png')
step("E 전체화면으로 해 둠", "if(!app._mxIsOn('law'))app.toggleModalFull('law');if(app._mxIsOn('repo'))app.toggleModalFull('repo');await W(300);return ok(app._mxIsOn('law')&&!app._mxIsOn('repo'),'법령 창만 전체화면')")
click("E 묶음 단추 [서식·문서함] 누를 곳", "[...$('lawLibraryModal').querySelectorAll('.lib-switch button')].find(b=>/서식/.test(b.textContent))")
step("E 실제 클릭 → 서식·문서함으로 · 앞 창 닫힘 · 전체화면 이어짐", "await W(1200);const m=$('documentRepoModal');const sw=[...m.querySelectorAll('.lib-switch button')];"
     "return [ok(m.classList.contains('show')&&!$('lawLibraryModal').classList.contains('show'),'서식·문서함 창만'),ok(sw[1].classList.contains('on')&&!sw[0].classList.contains('on'),'단추 표시 옮겨 감'),"
     "ok(app._mxIsOn('repo')&&m.classList.contains('mx-full'),'전체화면 이어짐'),ok(document.querySelectorAll('.modal.show').length===1,'열린 창 하나')].join(' · ')")
click("E 묶음 단추 [법령·매뉴얼] 누를 곳", "[...$('documentRepoModal').querySelectorAll('.lib-switch button')].find(b=>/법령/.test(b.textContent))")
step("E 실제 클릭 → 다시 법령·매뉴얼", "await W(1200);app.toggleModalFull('law');if(app._mxIsOn('repo'))app.toggleModalFull('repo');const a=$('lawLibraryModal').classList.contains('show')&&!$('documentRepoModal').classList.contains('show');"
     "app.closeModal('lawLibraryModal');await W(500);app.openDocumentRepo();await W(700);app.closeModal('documentRepoModal');await W(500);"
     "return [ok(a,'법령·매뉴얼 창만'),ok(document.body.style.position!=='fixed'&&!document.querySelector('.modal.show'),'닫은 뒤 화면 안 잠김'),ok(localStorage.getItem('libLast')==='repo','마지막에 본 쪽 기억: '+localStorage.getItem('libLast'))].join(' · ')")
click("E [자료실] 다시 누를 곳", "$('lawLibraryHeaderBtn')")
step("E 다시 열면 마지막에 본 서식·문서함", "await W(1200);const a=$('documentRepoModal').classList.contains('show')&&!$('lawLibraryModal').classList.contains('show');app.closeModal('documentRepoModal');await W(400);localStorage.removeItem('libLast');return ok(a,'서식·문서함이 열림')")
step("C 서식·문서함 기본 폴더(새로 쓰는 PC)", "app.allData.documentRepoFolders=[];await app.openDocumentRepo();await W(900);const n=names();const tree=$('documentRepoModal').innerText;"
     "return [ok(n.length===5&&!n.includes('매뉴얼')&&!n.includes('법령자료'),'폴더 5개: '+n.join(', ')),ok(n.includes('공통자료')&&app._getDocumentRepoFolders().find(f=>f.name==='공통자료').id===100006,'「공통자료」 번호는 예전 그대로'),"
     "ok(!/법령자료/.test(tree)&&/기안·공문서식/.test(tree),'창에도 안 보임')].join(' · ')", shot='menu_repo.png')
OLD = "['기안·공문서식','보고·회의서식','행정서식','예시공문','매뉴얼','법령자료','공통자료'].map((name,i)=>({id:100000+i,name,parentId:null,order:i}))"
step("D 예전 판 PC: 비어 있는 「매뉴얼」·「법령자료」만 치움", "app.closeModal('documentRepoModal');app.allData.documentRepoFolders=" + OLD + ";await app._repoDropDupDefaultFolders();const n=names();"
     "return [ok(n.length===5&&!n.includes('매뉴얼')&&!n.includes('법령자료'),'둘 다 치움: '+n.join(', '))].join(' · ')")
step("D 파일이 든 폴더·하위 폴더가 있는 폴더·이름을 바꾼 폴더는 그대로", "const real=app._getAllRepoDocuments.bind(app);"
     "app.allData.documentRepoFolders=" + OLD + ";app._getAllRepoDocuments=async()=>[...(await real()),{id:'x1',name:'법령.pdf',folderId:100005}];await app._repoDropDupDefaultFolders();const n1=names();"
     "app._getAllRepoDocuments=real;app.allData.documentRepoFolders=" + OLD + ".concat([{id:777,name:'소방 매뉴얼',parentId:100004,order:0}]);await app._repoDropDupDefaultFolders();const n2=names();"
     "app.allData.documentRepoFolders=" + OLD + ".map(f=>f.id===100005?Object.assign(f,{name:'우리 과 법령'}):f);await app._repoDropDupDefaultFolders();const n3=names();"
     "return [ok(n1.includes('법령자료')&&!n1.includes('매뉴얼'),'파일이 든 「법령자료」는 그대로(빈 「매뉴얼」만 치움)'),ok(n2.includes('매뉴얼')&&n2.includes('소방 매뉴얼'),'하위 폴더가 있는 「매뉴얼」은 그대로'),"
     "ok(n3.includes('우리 과 법령'),'이름을 바꾼 폴더는 그대로')].join(' · ')")
step("F 색 약속: 패널 머리는 남색 · 건너뛴 까닭은 보라", "app.closeModal('documentRepoModal');const mk=(t,i,o={})=>{const it=Object.assign({text:t,indent:i,completed:false},o);app.ensureChecklistItemId(it);return it};const ID=7993;"
     "app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);app.allData.workflows.unshift({id:ID,type:'manual',title:'색 시험',createdAt:new Date().toISOString(),checklist:[mk('단계',0),mk('할 일',1),mk('버튼으로 건너뜀',1,{skipped:true,skipReason:'2인 견적 (할 일)'})]});"
     "await app.saveDataImmediate();app.filterWorkflows();app.focusWorkflow(ID);await W(1500);const purple=c=>/139, 92, 246/.test(c);const hasPurple=g=>/(139, 92, 246|109, 40, 217|124, 58, 237|76, 29, 149|59, 7, 100)/.test(g);"
     "const head=getComputedStyle(document.querySelector('.ai-panel-header')).backgroundImage;const tog=getComputedStyle($('aiPanelToggleIcon')).backgroundImage;"
     "const r1=[...document.querySelectorAll('.item-title-text span')].find(x=>/사유:/.test(x.textContent));const c1=r1?getComputedStyle(r1).color:'';"
     "app.enterFocusEditMode();await W(900);const r2=[...document.querySelectorAll('span')].find(x=>x.offsetParent&&x.textContent.trim()==='(2인 견적 (할 일))');const c2=r2?getComputedStyle(r2).color:'';"
     "app._discardFocusEdit?.();app.exitFocusEditMode?.();await W(400);app.exitFocusMode();await W(400);app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID);await app.saveDataImmediate();app.filterWorkflows();"
     "return [ok(/13, 27, 46/.test(head)&&!hasPurple(head),'패널 머리 남색'),ok(!hasPurple(tog),'패널 여는 단추도 보라 아님'),ok(!r1||purple(c1),'일하는 화면 까닭 글자'+(r1?' 보라: '+c1:'는 접혀 있어 안 보임(보이면 보라)')),ok(purple(c2),'편집 화면 까닭 글자 보라: '+c2)].join(' · ')")
step("정리", "app.allData.documentRepoFolders=[];await app.saveDataImmediate();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps3.json', len(S))
