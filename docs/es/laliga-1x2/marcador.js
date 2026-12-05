'use strict';
const partidos = JSON.parse(document.getElementById('season').textContent);
const filtros = document.getElementById('filters');
const jornada = document.getElementById('round');
const equipo = document.getElementById('club');
const fuente = document.getElementById('source');
const porcentaje = new Intl.NumberFormat('es-ES', {style:'percent', minimumFractionDigits:1, maximumFractionDigits:1});
const clubes = new Set(partidos.flatMap(p => [p.local, p.visitante]));
for (const nombre of [...clubes].sort((a, b) => a.localeCompare(b, 'es'))) {
  equipo.add(new Option(nombre, nombre));
}

function actualizar() {
  const seleccion = partidos.filter(p =>
    (jornada.value === 'all' || p.jornada === jornada.value) &&
    (!equipo.value || p.local === equipo.value || p.visitante === equipo.value)
  );
  const pronostico = filtros.elements.pick.value;
  const filas = document.createDocumentFragment();
  let conocidos = 0;
  let aciertos = 0;
  for (const p of seleccion) {
    const local = p[fuente.value + '_local'];
    const visitante = p[fuente.value + '_visitante'];
    const completo = local != null && local !== '' && visitante != null && visitante !== '';
    let signo = 'Pendiente';
    if (completo) {
      signo = Number(local) > Number(visitante) ? '1' : Number(local) < Number(visitante) ? '2' : 'X';
      conocidos++;
      if (signo === pronostico) aciertos++;
    }
    const fila = document.createElement('tr');
    for (const valor of [p.fecha, p.local, completo ? local + '–' + visitante : 'Sin marcador', p.visitante, signo]) {
      const celda = document.createElement('td');
      celda.textContent = valor;
      fila.append(celda);
    }
    filas.append(fila);
  }
  document.getElementById('matches').replaceChildren(filas);
  document.getElementById('hits').textContent = aciertos + ' de ' + conocidos;
  document.getElementById('rate').textContent = conocidos ? porcentaje.format(aciertos / conocidos) : 'Sin datos';
  document.getElementById('missing').textContent = seleccion.length - conocidos;
  document.getElementById('scope').textContent = [jornada, equipo, fuente].map(c => c.selectedOptions[0].text).join(' · ');
}

filtros.addEventListener('submit', e => e.preventDefault());
filtros.addEventListener('change', actualizar);
actualizar();
filtros.hidden = false;
