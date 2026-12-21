// Returns the value of time freed at the supplied rate, not guaranteed cash savings.
function estimate({count, before, after, rate, monthly, upfront}) {
  const hours = count * (before - after) / 60;
  const net = hours * rate - monthly;
  return { hours, net, year: 12 * net - upfront, payback: net > 0 ? upfront / net : null };
}

if (typeof module !== 'undefined') module.exports = {estimate};
if (typeof document !== 'undefined') {
  const calculator = document.querySelector('#estimate');
  const money = x => x.toLocaleString('en-US', {style:'currency', currency:'USD', maximumFractionDigits:2});
  const display = (key, text) => { calculator.querySelector('[data-value="' + key + '"]').textContent = text };
  const update = () => {
    const inputs = [...calculator.querySelectorAll('input')];
    if (!inputs.every(i => i.validity.valid)) {
      for (const key of ['hours','net','payback','year']) display(key, 'Check inputs');
      return;
    }
    const values = Object.fromEntries(inputs.map(i => [i.name, i.valueAsNumber]));
    const {hours, net, year, payback} = estimate(values);
    display('hours', hours.toLocaleString('en-US',{maximumFractionDigits:2}) + ' h');
    display('net', money(net));
    display('year', money(year));
    display('payback', payback === null ? 'No payback' : payback === 0 ? 'Immediate' : payback < 0.1 ? '< 0.1 months' : payback.toFixed(1) + ' months');
  };
  calculator.addEventListener('input', update);
  calculator.querySelector('button').addEventListener('click', () => {
    calculator.querySelectorAll('input').forEach(i => { i.value = i.defaultValue });
    update();
  });
  calculator.querySelector('button').hidden = false;
  calculator.querySelectorAll('input').forEach(i => { i.disabled = false });
  update();
}
