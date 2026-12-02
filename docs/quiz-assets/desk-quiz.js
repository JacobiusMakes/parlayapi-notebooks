const form = document.getElementById('desk-quiz');
const questions = document.getElementById('desk-questions');
const status = document.getElementById('desk-result');
const button = form.querySelector('button');

async function loadQuiz() {
  const url = new URL('../downloads/sports-desk-quiz.xml', import.meta.url);
  const response = await fetch(url);
  if (!response.ok) throw new Error('Question bank unavailable');
  const bank = new DOMParser().parseFromString(await response.text(), 'application/xml');
  const items = Array.from(bank.querySelectorAll('quiz > question'));
  if (bank.querySelector('parsererror') || !items.length) throw new Error('Question bank unreadable');
  const grading = [];
  const groups = document.createDocumentFragment();
  items.forEach((item, number) => {
    const field = document.createElement('fieldset');
    field.style.marginBlock = '1.25rem';
    const legend = document.createElement('legend');
    legend.textContent = (number + 1) + '. ' + item.querySelector('questiontext > text').textContent;
    field.append(legend);
    const choices = Array.from(item.querySelectorAll('answer'));
    for (const [index, choice] of choices.entries()) {
      const label = document.createElement('label');
      label.style.display = 'block';
      label.style.padding = '.3em';
      const radio = document.createElement('input');
      radio.type = 'radio';
      radio.name = 'question-' + number;
      radio.required = true;
      radio.value = index;
      label.append(radio, ' ' + choice.querySelector('text').textContent);
      field.append(label);
    }
    const correct = choices.findIndex(choice => choice.getAttribute('fraction') === '100');
    if (correct < 0) throw new Error('Question has no scoring key');
    const feedback = document.createElement('p');
    feedback.hidden = true;
    field.append(feedback);
    grading.push({ field, feedback, correct, reason: item.querySelector('generalfeedback > text').textContent });
    groups.append(field);
  });
  questions.append(groups);
  button.hidden = false;
  form.addEventListener('submit', event => {
    event.preventDefault();
    let score = 0;
    for (const row of grading) {
      const match = Number(row.field.querySelector(':checked').value) === row.correct;
      if (match) score++;
      row.feedback.textContent = (match ? 'Correct. ' : 'Review this call. ') + row.reason;
      row.feedback.hidden = false;
    }
    status.textContent = 'You scored ' + score + ' of ' + grading.length + '. See each answer for the explanation.';
  });
  form.addEventListener('input', () => {
    status.textContent = '';
    for (const row of grading) row.feedback.hidden = true;
  });
}
loadQuiz().catch(() => {
  status.textContent = 'The browser quiz could not load. The question bank is available for download below.';
});
