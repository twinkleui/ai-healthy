const get = (id) => document.getElementById(id);
const questions = [
  { title: '哪里疼？', label: '疼痛位置', options: ['上腹', '肚脐周围', '下腹'] },
  { title: '有多疼？', label: '疼痛程度', options: ['轻微', '影响活动', '难以忍受'] },
  { title: '现在还疼吗？', label: '当前变化', options: ['不疼了', '好些了', '差不多', '更疼了'] },
  { title: '还有哪些不适？', label: '其他不适', options: ['发热', '呕吐', '腹泻', '都没有'], multiple: true },
];
const followUps = [
  { key: 'onset', title: '饭后多久开始打嗝？', label: '打嗝开始', options: ['刚吃完', '约半小时', '1 小时以上', '记不清'] },
  { key: 'ongoing', title: '现在还在打嗝吗？', label: '目前打嗝', options: ['还在打嗝', '已经停了', '时有时无', '说不清'] },
  { key: 'meal', title: '晚饭偏油还是偏清淡？', label: '晚饭情况', options: ['偏油腻', '偏清淡', '和平时一样', '记不清'] },
  { key: 'walk', title: '走动多久后好一些？', label: '走动缓解', options: ['不到 5 分钟', '约 5–15 分钟', '超过 15 分钟', '记不清'] },
];
const hiccupObservation = {
  还在打嗝: '可以补记一共持续了多久，以及是否影响吃饭或说话。',
  已经停了: '可以记下大约什么时候停下，以及下一餐后有没有再出现。',
  时有时无: '可以留意每次持续多久，两次打嗝之间隔了多久。',
  说不清: '下次打嗝时，可以记下出现时间和当时在做什么。',
};
const example = '我午饭后开始肚子疼，持续了半小时。晚饭后一小时又疼了，还伴有腹胀。想问问是什么情况？';
const initialSections = {
  clues: ['目前的线索', '先看腹痛出现的时间，以及是否与进食一起发生。'],
  next: ['接下来可以留意', '记录发作时间、位置、持续时长和当前变化，有助于就诊时说明。'],
  care: ['什么时候需要就医', '如果腹痛反复发作，建议就诊。突然剧烈腹痛、呕血或黑色柏油样便，请立即就医。'],
  note: ['补充说明', '你可以继续补充，文字会并入这一轮记录。'],
};
let state;
let timer;
const content = document.querySelector('.content');
const input = get('input');
const details = get('details');
const el = (tag, value, css) => {
  const node = document.createElement(tag);
  if (value) node.textContent = value;
  if (css) node.className = css;
  return node;
};
function button(label, action, style = 'text-button') {
  const node = el('button', label, style);
  node.type = 'button';
  node.addEventListener('click', action);
  return node;
}
function reset() {
  clearTimeout(timer);
  if (details.open) details.close();
  state = { raw: '', answers: questions.map(() => []), notes: [], step: 0, expanded: false,
    pending: false, changed: [], latest: '', editing: null, rendered: {}, receipt: '', updated: false,
    followUps: {}, followUpAnswers: {} };
  input.value = '';
  render();
  content.scrollTop = 0;
}
function initialFacts() {
  if (state.raw === example) return ['餐后腹痛、腹胀', '午饭后疼了半小时', '晚饭后一小时再发'];
  return state.raw ? [state.raw] : [];
}
function answerRows() {
  return questions.flatMap(({ label }, index) => state.answers[index].length
    ? [{ label, key: index, value: state.answers[index].join('、') }] : []);
}
function noteRows() {
  return state.notes.map((value, key) => ({ label: '文字补充', key, value }));
}
function followUpRows() {
  return followUps.flatMap(({ key, label }) =>
    state.followUpAnswers[key] ? [{ key, label, value: state.followUpAnswers[key] }] : []);
}
function nextFollowUp() {
  return followUps.find(({ key }) => Object.hasOwn(state.followUps, key) && !state.followUpAnswers[key]);
}
function collectFollowUps(value, noteIndex) {
  if (/打嗝/.test(value) && !/(?:没有|没再|不再|不)打嗝/.test(value)) {
    const hasTime = /刚吃完|(?:饭后|餐后)[^，。；]{0,8}(?:分钟|半小时|[一两1-9]\s*小时)/.test(value);
    const hasStatus = /停了|已经好了|现在还在|现在还一直|刚停止/.test(value);
    if (!hasTime && !state.followUpAnswers.onset) state.followUps.onset = noteIndex;
    if (!hasStatus && !state.followUpAnswers.ongoing) state.followUps.ongoing = noteIndex;
  }
  if (/晚饭后.*(?:胀|不舒服)/.test(value) && !/偏油|油腻|清淡/.test(value) && !state.followUpAnswers.meal) {
    state.followUps.meal = noteIndex;
  }
  if (/(?:走动|散步|走路).*(?:好|缓解|轻)/.test(value) && !/(?:分钟|半小时|小时)/.test(value) && !state.followUpAnswers.walk) {
    state.followUps.walk = noteIndex;
  }
}
function commitFollowUp(question, value) {
  state.editing = null;
  if (state.followUpAnswers[question.key] === value) { render(); return; }
  state.followUpAnswers[question.key] = value;
  queueReply(question.label, value, ['clues', 'next'], true);
}
function renderFacts() {
  const target = get('facts');
  const extra = [...answerRows(), ...noteRows(), ...followUpRows()].map(({ label, value }) => ({
    text: label + ' · ' + value, hot: label === state.latest,
  }));
  const facts = [
    ...extra.filter((item) => item.hot).slice(-1),
    ...extra.filter((item) => !item.hot).reverse(),
    ...initialFacts().map((text) => ({ text })),
  ];
  const list = el('ol', '', 'facts-list');
  facts.slice(0, 4).forEach(({ text, hot }, index) => {
    const li = el('li', '', hot ? 'new' : '');
    li.append(el('b', String(index + 1)), el('span', text));
    list.append(li);
  });
  target.replaceChildren(state.raw ? list : el('p', '等待发送', 'empty'));
  get('facts-button').disabled = !state.raw;
}
function commit(index, values) {
  const previous = state.answers[index].join('、');
  state.answers[index] = values;
  state.step = questions.findIndex((_, i) => !state.answers[i].length);
  if (state.step === -1) state.step = questions.length;
  state.editing = null;
  if (previous !== values.join('、')) {
    queueReply(questions[index].label, values.join('、'), index < 2 ? ['clues'] : ['next', 'care']);
  } else {
    render();
  }
}
function renderQuestions() {
  const target = get('questions');
  const step = state.step;
  const followUp = nextFollowUp();
  get('questions-title').textContent = '进一步追问';
  get('questions-button').disabled = !state.raw || Boolean(followUp);
  get('questions-button').hidden = Boolean(followUp);
  get('question-mark').hidden = !followUp;
  if (!state.raw) {
    target.replaceChildren(el('p', '等待提问', 'empty'));
    return;
  }
  if (followUp) {
    const choices = el('div', '', 'options two');
    followUp.options.forEach((option) => choices.append(button(option, () => {
      commitFollowUp(followUp, option);
      target.querySelector('button')?.focus();
    }, 'choice')));
    target.replaceChildren(el('p', followUp.title, 'question'), choices);
    return;
  }
  if (step === questions.length) {
    target.replaceChildren(el('p', '暂无追问', 'done-copy'),
      button('查看四项回答 ↗', () => showDetails('answers')),
      button('打字补充', () => { state.editing = null; renderComposer(); input.focus(); }));
    return;
  }
  const q = questions[step];
  const values = [...state.answers[step]];
  const choices = el('div', '', q.options.length === 4 ? 'options two' : 'options');
  const nav = el('div', '', 'question-nav');
  const back = button('‹ 上一题', () => { state.step--; render(); get('questions').querySelector('.choice')?.focus(); });
  back.style.visibility = step ? 'visible' : 'hidden';
  const dots = el('span', '', 'dots');
  dots.setAttribute('aria-label', '第 ' + (step + 1) + ' / 4 题');
  questions.forEach((_, i) => dots.append(el('i', '', i === step ? 'active' : '')));
  const done = button(q.multiple ? '完成' : '详情', () => q.multiple
    ? commit(step, q.options.filter((option) => values.includes(option)))
    : showDetails('answers'));
  if (q.multiple) done.disabled = !values.length;
  q.options.forEach((option) => {
    const choice = button(option, () => {
      if (!q.multiple) { commit(step, [option]); get('questions').querySelector('button')?.focus(); return; }
      const at = values.indexOf(option);
      if (at >= 0) values.splice(at, 1);
      else if (option === '都没有') values.splice(0, values.length, option);
      else {
        const none = values.indexOf('都没有');
        if (none >= 0) values.splice(none, 1);
        values.push(option);
      }
      [...choices.children].forEach((node) => node.setAttribute('aria-pressed', String(values.includes(node.textContent))));
      done.disabled = !values.length;
    }, 'choice');
    choice.setAttribute('aria-pressed', String(values.includes(option)));
    choices.append(choice);
  });
  nav.append(back, dots, done);
  target.replaceChildren(el('p', q.title, 'question'), choices, nav);
}
function response() {
  const [place, intensity, status, symptoms] = state.answers.map((values) => values.join('、'));
  const severe = intensity === '难以忍受';
  const worse = status === '更疼了';
  const symptomsText = symptoms && symptoms !== '都没有' ? '，并记录了' + symptoms : '';
  const exampleClue = state.raw === example;
  const main = exampleClue ? '饭后反复腹痛，还伴有腹胀。' : '已记录你的描述。';
  let summary = main + '可以先补充疼痛位置和现在的变化。';
  if (place && !status) summary = main + '已明确疼痛在' + place + '，再看看疼痛有没有变化。';
  if (status) summary = '目前反馈为「' + status + '」' + symptomsText + '。' +
    (exampleClue ? '如果腹痛再次发作，记下发作时间和持续多久。' : '可继续补充发作时间和持续多久。');
  if (state.notes.length) summary = '已把你补充的信息并入本轮。' + (status ? '当前变化为「' + status + '」。' : '可继续补充疼痛位置和当前变化。');
  const priority = severe ? '疼痛难以忍受，请尽快寻求线下急诊评估。'
    : worse ? '疼痛正在加重，建议尽快就医评估。' : '';
  let clues = [
    exampleClue ? (place === '上腹' ? '你补充了上腹疼痛。饭后上腹不适和腹胀有时与消化不良有关，仍需要结合后续变化。'
      : '这次主要是饭后腹痛并伴腹胀。' + (place ? '你补充的位置是' + place + '。' : '疼痛位置还待确认。'))
      : (place ? '你补充的位置是' + place + '。' : '疼痛位置还待确认。'),
    intensity ? '疼痛程度记录为「' + intensity + '」。' : '',
  ].join('');
  let next = (status ? '当前变化为「' + status + '」' + symptomsText + '。' : '') + initialSections.next[1];
  if (Object.keys(state.followUps).length) {
    const rows = followUpRows();
    const question = nextFollowUp();
    const noteIndex = question ? state.followUps[question.key] : Math.max(...Object.values(state.followUps));
    summary = '已把「' + state.notes[noteIndex] + '」加入本轮。' +
      (question ? '右卡还有一处需要确认。' : '已同步你刚才选的答案。');
    clues = (exampleClue ? '本轮已记录饭后腹痛和腹胀。' : '已记录你的原始描述。') +
      ' 这次补充：「' + state.notes[noteIndex] + '」。' +
      rows.map(({ label, value }) => label + '：' + value + '。').join('');
    if (question?.key === 'onset') next = '可以回想打嗝是刚吃完就开始，还是隔了一段时间才开始。';
    else if (question?.key === 'ongoing') next = '先确认现在是否还在打嗝，或者已经停了。';
    else if (question?.key === 'meal') next = '可以回想这顿晚饭和平时相比，吃得偏油还是偏清淡。';
    else if (question?.key === 'walk') next = '可以回想走动多久后感觉好一些。';
    else if (state.followUpAnswers.walk) next = '下次可以把饭后腹胀的时间、走动前后的变化和打嗝一起记下来。';
    else if (state.followUpAnswers.ongoing) next = hiccupObservation[state.followUpAnswers.ongoing] || initialSections.next[1];
  }
  return { summary, priority, clues, next, care: priority + initialSections.care[1],
    note: state.notes.length ? state.notes.map((text) => '你补充了「' + text + '」。').join('\n') : initialSections.note[1] };
}
function queueReply(label, value, affected, immediate = false) {
  const current = response();
  state.changed = [...new Set([...(state.pending ? state.changed : []), ...affected])];
  state.pending = !immediate;
  state.latest = label;
  state.receipt = label ? ('已收到 · ' + label + '：' + value) : '';
  // Care and its short alert become available as soon as a structured answer warrants them.
  if (current.priority) {
    state.rendered = { ...state.rendered, priority: current.priority, care: current.care };
  }
  clearTimeout(timer);
  if (immediate) {
    state.rendered = current;
    state.updated = true;
    render();
    return;
  }
  render();
  timer = setTimeout(() => {
    state.rendered = response();
    state.pending = false;
    state.updated = true;
    renderReply();
  }, 700);
}
const replySections = {};
Object.entries(initialSections).forEach(([key, [title]]) => {
  const section = el('section');
  const paragraph = el('p');
  section.append(el('h3', title), paragraph);
  if (key === 'care') {
    const link = el('a', 'NHS · 腹痛就医指引 ↗');
    link.href = 'https://www.nhs.uk/symptoms/stomach-ache/';
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    section.append(link);
  }
  get('reply-body').append(section);
  replySections[key] = { section, paragraph };
});
function write(node, value) { if (node.textContent !== value) node.textContent = value; }
function renderReply() {
  get('prompts').hidden = Boolean(state.raw);
  get('reply').hidden = !state.raw;
  const receipt = get('receipt');
  receipt.hidden = !state.receipt;
  write(receipt, state.receipt);
  write(get('reply-status'), state.pending ? (state.receipt ? '合并到本轮中…' : '正在整理…')
    : Object.keys(state.followUps).length ? '本轮回复已更新'
    : state.answers.every((values) => values.length) ? '已综合四项回答' : state.updated && state.receipt ? '回复已更新' : '初步回复');
  write(get('summary'), state.rendered.summary || '已收到你的描述。你可以边看回复，边补充上面的追问。');
  const priority = get('priority');
  // Re-evaluate the priority immediately even if edits remove the previous alert.
  const live = state.raw ? response().priority : '';
  write(priority, live);
  priority.hidden = !live;
  Object.entries(replySections).forEach(([key, { section, paragraph }]) => {
    write(paragraph, key === 'care' ? response().care : (state.rendered[key] || initialSections[key][1]));
    section.classList.toggle('updated', !state.pending && state.changed.includes(key));
    if (key === 'note') section.hidden = !state.notes.length;
  });
  get('reply-body').hidden = !state.expanded;
  get('expand').setAttribute('aria-expanded', String(state.expanded));
  write(get('expand'), state.expanded ? '收起完整回复 ⌃' : '展开完整回复 ⌄');
}
function renderComposer() {
  const editing = state.editing;
  const followUp = editing?.kind === 'followUp' ? followUps.find(({ key }) => key === editing.index) : null;
  write(get('composer-label'), editing?.kind === 'answer' ? '修改 · ' + questions[editing.index].label
    : followUp ? '修改 · ' + followUp.label
    : editing?.kind === 'note' ? '修改文字补充' : state.raw ? '补充到本轮问诊' : '描述你的情况');
  input.placeholder = state.raw ? '想到更多情况，可以直接补充' : '比如，午饭后开始腹痛';
  get('send').disabled = !input.value.trim();
  get('cancel-edit').hidden = !editing;
}
function render() {
  renderFacts();
  renderQuestions();
  renderReply();
  renderComposer();
}
function showDetails(mode) {
  write(get('detail-title'), mode === 'facts' ? '你已提供的信息' : '本轮补充详情');
  const target = get('detail-content');
  const list = el('dl');
  function addRow(label, value, edit) {
    const row = el('div');
    row.append(el('dt', label), el('dd', value));
    if (edit) row.append(button('修改', edit));
    list.append(row);
  }
  function edit(kind, index, value) {
    details.close();
    if (!state.editing) state.draft = input.value;
    state.editing = { kind, index };
    input.value = value;
    renderComposer();
    input.focus();
  }
  if (mode === 'facts') addRow('原始描述', state.raw);
  questions.forEach(({ label }, index) => {
    const value = state.answers[index].join('、');
    addRow(label, value || '待补充', () => edit('answer', index, value));
  });
  noteRows().forEach(({ label, value, key }) => addRow(label, value, () => edit('note', key, value)));
  followUpRows().forEach(({ label, value, key }) => addRow(label, value, () => edit('followUp', key, value)));
  target.replaceChildren(list);
  details.showModal();
}
get('composer').addEventListener('submit', (event) => {
  event.preventDefault();
  const value = input.value.trim();
  if (!value) return;
  input.value = '';
  if (!state.raw) { state.raw = value; queueReply('', '', []); return; }
  const edit = state.editing;
  state.editing = null;
  if (edit) input.value = state.draft || '';
  state.draft = '';
  if (edit?.kind === 'answer') { commit(edit.index, [value]); return; }
  if (edit?.kind === 'followUp') { commitFollowUp(followUps.find(({ key }) => key === edit.index), value); return; }
  const noteIndex = edit?.kind === 'note' ? edit.index : state.notes.length;
  state.notes[noteIndex] = value;
  if (edit?.kind === 'note') {
    for (const [key, source] of Object.entries(state.followUps)) {
      if (source === noteIndex && !state.followUpAnswers[key]) delete state.followUps[key];
    }
  }
  collectFollowUps(value, noteIndex);
  queueReply('文字补充', value, ['note', 'clues', 'next'], Object.keys(state.followUps).length > 0);
});
input.addEventListener('input', renderComposer);
get('example').addEventListener('click', () => { input.value = example; renderComposer(); input.focus(); });
get('followup-example').addEventListener('click', () => {
  reset();
  state.raw = example;
  state.answers = [['上腹'], ['轻微'], ['好些了'], ['都没有']];
  state.step = questions.length;
  state.expanded = true;
  state.rendered = response();
  input.value = '晚饭后还一直打嗝。';
  render();
  input.focus();
});
get('restart').addEventListener('click', reset);
get('close').addEventListener('click', () => details.close());
details.addEventListener('click', (event) => { if (event.target === details) details.close(); });
get('cancel-edit').addEventListener('click', () => {
  state.editing = null;
  input.value = state.draft || '';
  state.draft = '';
  renderComposer();
  input.focus();
});
get('facts-button').addEventListener('click', () => showDetails('facts'));
get('questions-button').addEventListener('click', () => showDetails('answers'));
get('expand').addEventListener('click', () => {
  state.expanded = !state.expanded;
  renderReply();
  if (!state.expanded) get('reply').scrollIntoView({ block: 'nearest' });
});
reset();
