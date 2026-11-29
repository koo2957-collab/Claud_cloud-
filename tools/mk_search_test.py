# 검색 넓히기 시험 대본 → steps3.json      python mk_search_test.py
#   검색칸에 실제로 타자: 업무팁·처리결과·기록·건너뛴 까닭·서식 이름·붙인 파일 이름(첨부·처리결과 첨부·예시)·업무내용에 있는 말로도 업무가 나옴 ·
#   카드에 「찾은 곳」(어디서 찾았는지 + 둘레 글) · 제목에서 찾았으면 「찾은 곳」 없음 · 2곳 넘으면 「외 n곳」 · 목록형에도 ·
#   「찾은 곳」 실제 클릭 → 그 업무의 그 할 일로(단계 펼침) · 검색어를 지우면 「찾은 곳」 사라짐 · 없는 말은 0건 · 글 속 기호는 글자로만(실행 안 됨)
import json, os
here = os.path.dirname(os.path.abspath(__file__))
P = ("(async()=>{try{const W=ms=>new Promise(r=>setTimeout(r,ms));const $=id=>document.getElementById(id);"
     "const ok=(c,t)=>(c?'✓ ':'✗ ')+t;const vis=el=>!!el&&el.getBoundingClientRect().width>0;app.checkBackupReminder=()=>{};const ID=7994,ID2=7995;"
     "const cards=()=>[...document.querySelectorAll('#workflowList [id^=workflow-]')].filter(vis).map(c=>+c.id.replace('workflow-',''));"
     "const hits=id=>[...document.querySelectorAll('#workflow-'+id+' .wf-hit')].map(h=>h.textContent.trim());"
     "const find=async t=>{const i=$('mainSearchInput');i.value=t;i.dispatchEvent(new Event('input',{bubbles:true}));await W(500)};")
E = "}catch(e){return 'ERR '+e.message+' '+(e.stack||'').split('\\n')[1]}})()"
S = []
def step(label, js, **kw): S.append({'label': label, 'js': P + js + E, **kw})
def click(label, js): S.append({'label': label, 'pt': True, 'js': P + 'const el=' + js + ';const r=el.getBoundingClientRect();return JSON.stringify([r.x+r.width/2,r.y+r.height/2])' + E}); S.append({'clickpt': 1})

step("A 준비: 글 칸마다 다른 낱말을 넣은 업무", "document.querySelectorAll('.modal.show').forEach(m=>m.classList.remove('show'));$('welcomeModal')?.remove();localStorage.setItem('deadlineNotifyMode','off');window.__x=0;"
     "const mk=(t,i,o={})=>{const it=Object.assign({text:t,indent:i,completed:false},o);app.ensureChecklistItemId(it);return it};"
     "app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID&&w.id!==ID2);"
     "const a=mk('견적서 받기',1,{tip:{type:'text',content:'먼저 사업부서에 확인합니다. 나라장터 공고는 7일 이상 올려야 합니다. <img src=x onerror=window.__x=1>',saved:true},formats:[{name:'산출내역서 양식.hwpx',id:'f1'}]});"
     "const b=mk('계약 맺기',1,{completed:true,completedAt:new Date().toISOString(),result:{text:'가람상사와 1,450만원에 계약',summary:''}});"
     "const c=mk('납품 받기',1,{repeat:true,logs:[{id:'l1',date:localDateStr(),text:'1차분 토너 20개 입고',at:Date.now()}]});"
     "const d=mk('2인 견적 받기',1,{skipped:true,skipReason:'금액이 적어 해당 없음'});"
     "app.allData.workflows.unshift({id:ID,type:'manual',title:'검색 시험 업무',content:'분기마다 하는 소모품 구입입니다',createdAt:new Date().toISOString(),checklist:[mk('준비',0),a,mk('계약',0),b,c,d]});"
     "app.allData.workflows.unshift({id:ID2,type:'manual',title:'나라장터 교육 신청',createdAt:new Date().toISOString(),checklist:[mk('신청',0),mk('신청서 내기',1)]});"
     "app.checklistDetails[ID+'-'+a.itemId]={attachments:[{name:'비교견적표.xlsx',size:10}]};app.checklistDetails[ID+'-r-'+b.itemId]={attachments:[{name:'계약서 스캔본.pdf',size:10}]};app.checklistDetails[ID+'-t-'+a.itemId]={attachments:[{name:'작성례 사진.png',size:10}]};"
     "await app.saveDataImmediate();app.filterWorkflows();await W(700);window.__a=app.allData.workflows.find(w=>w.id===ID).checklist.indexOf(a);"
     "return [ok(cards().includes(ID)&&cards().includes(ID2),'업무 둘 보임'),ok(!document.querySelector('.wf-hits'),'검색 전엔 「찾은 곳」 없음'),ok(/업무팁/.test($('mainSearchInput').placeholder),'검색칸 안내: '+$('mainSearchInput').placeholder)].join(' · ')")
S.append({'label': 'B 검색칸 누르기', 'pt': True, 'js': P + "const r=$('mainSearchInput').getBoundingClientRect();return JSON.stringify([r.x+40,r.y+r.height/2])" + E}); S.append({'clickpt': 1})
S.append({'text': '나라장터'})
step("B 실제 타자 「나라장터」 → 업무팁에서 찾은 업무 + 제목에서 찾은 업무", "await W(700);const h=hits(ID);"
     "return [ok(cards().includes(ID)&&cards().includes(ID2),'둘 다 나옴'),ok(h.length===1&&/^업무팁/.test(h[0])&&/견적서 받기/.test(h[0])&&/나라장터 공고는 7일/.test(h[0]),'찾은 곳: '+h.join(' / ')),"
     "ok(hits(ID2).length===0,'제목에서 찾은 업무엔 「찾은 곳」 없음'),ok(window.__x===0&&/<img/.test(h[0]||'')===false||window.__x===0,'글 속 기호 실행 안 됨')].join(' · ')", shot='search_card.png')
click("C 「찾은 곳」 누를 곳", "document.querySelector('#workflow-'+ID+' .wf-hit')")
step("C 「찾은 곳」 실제 클릭 → 그 업무의 그 할 일로", "await W(1800);const row=[...document.querySelectorAll('.item-title-text')].find(x=>/견적서 받기/.test(x.textContent));"
     "const r=[ok(app.focusMode&&app.focusedWorkflowId===ID,'그 업무가 열림'),ok(vis(row),'그 할 일 줄이 보임(단계 펼침)')].join(' · ');app.exitFocusMode();await W(600);return r")
step("D 다른 칸들: 처리결과 · 기록 · 건너뛴 까닭 · 서식 · 파일 이름 · 업무내용", "const t={};for(const [k,w] of [['가람상사','처리결과'],['토너 20개','기록'],['금액이 적어','건너뛴 까닭'],['산출내역서','서식'],['비교견적표','첨부'],['계약서 스캔본','처리결과 첨부'],['작성례 사진','예시·사진'],['분기마다','업무내용'],['계약 맺기','할 일']]){"
     "await find(k);const h=hits(ID);t[w]=cards().includes(ID)&&!cards().includes(ID2)&&h.length>=1&&h[0].indexOf(w)===0?'':(k+' → '+(h[0]||'안 나옴'))}"
     "const bad=Object.entries(t).filter(([,v])=>v);return ok(!bad.length,bad.length?'안 된 칸: '+bad.map(([k,v])=>k+'('+v+')').join(', '):'아홉 칸 모두 찾고 「찾은 곳」 맨 앞에 그 칸 이름')")
step("E 여러 곳 · 목록형 · 없는 말 · 지우면 사라짐", "await find('견적');const h=hits(ID);const more=document.querySelector('#workflow-'+ID+' .wf-hit-more')?.textContent||'';"
     "app.setViewMode?.('list');await W(600);const row=document.querySelector('#workflow-'+ID+' .wf-row-title');const inl=row?row.querySelectorAll('.wf-hit').length:-1;app.setViewMode?.('grid');await W(500);"
     "await find('없는말없는말');const none=cards().length;await find('');"
     "return [ok(h.length===2&&/외 \\d+곳/.test(more),'카드엔 두 곳 + 「'+more+'」'),ok(inl===1||inl===-1,'목록형 줄엔 한 곳('+inl+')'),ok(none===0,'없는 말은 0건'),ok(!document.querySelector('.wf-hits')&&cards().includes(ID2),'지우면 「찾은 곳」 사라지고 모두 보임')].join(' · ')")
step("정리", "await find('');app.allData.workflows=app.allData.workflows.filter(w=>w.id!==ID&&w.id!==ID2);Object.keys(app.checklistDetails).filter(k=>k.indexOf(ID+'-')===0).forEach(k=>delete app.checklistDetails[k]);await app.saveDataImmediate();app.filterWorkflows();return 'ok'")

json.dump(S, open(os.path.join(here, 'steps3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('steps3.json', len(S))
