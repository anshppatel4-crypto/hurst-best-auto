{
const {hours, days, es} = JSON.parse(document.getElementById('data').textContent);
const $ = s => document.querySelector(s);
const clock = h => `${h % 12 || 12} ${h < 12 ? 'am' : 'pm'}`;

// Open or closed, always in the shop's own time zone.
const tick = () => {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', {timeZone: 'America/Chicago', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23'}).formatToParts(new Date()).map(x => [x.type, x.value]));
  const d = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].indexOf(p.weekday), now = +p.hour + p.minute / 60, h = hours[d];
  let text;
  if (h && now >= h[0] && now < h[1]) text = es ? `Abierto hoy hasta las ${clock(h[1])}` : `Open now until ${clock(h[1])}`;
  else {
    let n = h && now < h[0] ? 0 : 1;
    while (!hours[(d + n) % 7]) n++;
    const i = (d + n) % 7, at = clock(hours[i][0]);
    const when = n === 0 ? (es ? 'hoy' : 'today') : n === 1 ? (es ? 'mañana' : 'tomorrow') : es ? 'el ' + days[i].toLowerCase() : days[i];
    text = es ? `Cerrado. Abrimos ${when} a las ${at}` : `Closed now. Opens ${when} at ${at}`;
  }
  $('#status').textContent = text;
  document.querySelectorAll('#hours tr').forEach((r, i) => r.classList.toggle('today', i === d));
};
tick(); setInterval(tick, 60000);

// Services: side panel on wide screens, accordion on phones.
const items = [...document.querySelectorAll('#svc > li')];
const phone = matchMedia('(max-width:860px)');
items.forEach(li => li.querySelector('button').onclick = () => {
  const shut = phone.matches && li.classList.contains('on');
  for (const x of items) {
    const on = x === li && !shut;
    x.classList.toggle('on', on);
    x.querySelector('button').setAttribute('aria-expanded', on);
  }
  if (phone.matches && li.getBoundingClientRect().top < 72) li.scrollIntoView();
});

// Tire age from the DOT week and year.
const dot = $('#dot'), out = $('#out');
const age = () => {
  dot.value = dot.value.replace(/\D/g, '');
  const w = +dot.value.slice(0, 2), y = 2000 + +dot.value.slice(2);
  if (dot.value.length < 4) return out.textContent = es ? 'Son cuatro dígitos: semana y año.' : 'It’s four digits: the week, then the year.';
  const yrs = (Date.now() - Date.UTC(y, 0, 1 + (w - 1) * 7)) / 31557600000;
  if (w < 1 || w > 53 || yrs < 0) return out.textContent = es ? 'Esa fecha no es válida. Los primeros dos dígitos son la semana, de 01 a 53.' : 'That isn’t a valid date. The first two digits are the week, 01 to 53.';
  const n = Math.floor(yrs), a = es ? (n < 1 ? 'Menos de un año.' : `Unos ${n} año${n > 1 ? 's' : ''}.`.replace('Unos 1 ', 'Cerca de 1 ')) : n < 1 ? 'Less than a year old.' : `About ${n} year${n > 1 ? 's' : ''} old.`;
  out.textContent = a + ' ' + (yrs >= 10 ? (es ? 'Ya es hora de cambiarla.' : 'Time to replace it.') : yrs >= 6 ? (es ? 'Revísela cada año por si tiene grietas.' : 'Have it checked every year for cracks.') : (es ? 'La edad está bien. Revise el dibujo.' : 'Age is fine. Check the tread.'));
};
dot.oninput = age; age();
$('#age').onsubmit = ev => ev.preventDefault();
}
