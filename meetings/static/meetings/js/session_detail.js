// document.addEventListener('DOMContentLoaded', () => {
//   // Materialize select init
//   M.FormSelect.init(document.querySelectorAll('select'));

//   const meetingId = "{{ meeting.id }}";
//   const chatLog   = document.getElementById('chatLog');
//   const agentSel  = document.getElementById('chatAgent');
//   const textInp   = document.getElementById('chatText');
//   const sendBtn   = document.getElementById('chatSend');
//   const ctx       = document.getElementById('voteChart').getContext('2d');
//   const annList   = document.querySelector('#announcements .list-group');
//   let voteChart;

//   // Chatlarni yuklash
//   function loadTranscripts() {
//     fetch(`/api/meetings/${meetingId}/transcripts/`)
//       .then(r=>r.json())
//       .then(data=>{
//         chatLog.innerHTML = '';
//         data.forEach(msg=>{
//           const div = document.createElement('div');
//           div.className = 'chat-bubble ' + (msg.speaker==='User'?'user':'agent');
//           div.textContent = `[${new Date(msg.timestamp).toLocaleTimeString()}] ${msg.speaker}: ${msg.content}`;
//           chatLog.append(div);
//         });
//         chatLog.scrollTop = chatLog.scrollHeight;
//       });
//   }

//   // Ovoz board & chart
//   function loadVotes() {
//     fetch(`/api/meetings/${meetingId}/`)
//       .then(r=>r.json())
//       .then(data=>{
//         // Faction bo‘yicha ovozlar boob
//         const factions = {};
//         data.votes.forEach(v=>{
//           // v.agent -> agent ID, need fetch agent.faction?
//           // Soddaligi uchun bir vote per agent
//           factions[v.agent] = v.choice;
//         });
//         // Aniq Brigade bo‘linishi uchun backend’da grouplang
//         // ... (lekin progress va pie chart)
//         const counts = {Yes:0,No:0,Abstain:0};
//         data.votes.forEach(v=> counts[v.choice]++);
//         const labels = ['Ha','Yo‘q','Qarorsiz'];
//         const vals   = [counts.Yes,counts.No,counts.Abstain];
//         if (voteChart) voteChart.destroy();
//         voteChart = new Chart(ctx,{type:'pie',data:{labels,datasets:[{data:vals}]}});

//         // Progress bars yangilash
//         document.querySelectorAll('.progress-bar').forEach(bar=>{
//           const val = counts[bar.dataset.choice]||0;
//           bar.style.width = (val/data.agents.length*100)+'%';
//         });
//       });
//   }

//   // E'lonlar (statik misol)
//   const sampleAnnouncements = [
//     'Majlis boshlandi',
//     'Taqdimot uchun tayyor turilsin',
//     'So‘rovnoma yakunlandi'
//   ];
//   sampleAnnouncements.forEach(text=>{
//     const li = document.createElement('li');
//     li.className = 'list-group-item';
//     li.textContent = text;
//     annList.append(li);
//   });

//   // Chat yuborish
//   sendBtn.addEventListener('click',()=>{
//     const choice = agentSel.value; 
//     const content= textInp.value.trim();
//     if (!content) return;
//     const targets = choice==='all'
//       ? [...agentSel.options].filter(o=>o.value!=='all').map(o=>+o.value)
//       : [+choice];
//     Promise.all(targets.map(id=>
//       fetch(`/api/meetings/${meetingId}/chat/`,{
//         method:'POST',
//         headers:{'Content-Type':'application/json'},
//         body: JSON.stringify({agent_id:id,messages:[{role:'user',content}]})
//       })
//     )).then(_=>{
//       textInp.value='';
//       loadTranscripts();
//       loadVotes();
//     });
//   });

//   // Dastlab yuklash
//   loadTranscripts();
//   loadVotes();
// });

// function loadVotes() {
//   fetch(`/api/meetings/${meetingId}/`)
//     .then(r => r.json())
//     .then(data => {
//       // chart uchun vote Choice bo'yicha sanash
//       const counts = { Yes: 0, No: 0, Abstain: 0 };
//       data.votes.forEach(v => counts[v.choice]++);

//       const labels = ['Ha','Yo‘q','Qarorsiz'];
//       const values = [counts.Yes, counts.No, counts.Abstain];

//       if (voteChart) voteChart.destroy();
//       voteChart = new Chart(ctx, {
//         type: 'pie',
//         data: { labels, datasets: [{ data: values }] }
//       });
//     });
// }
