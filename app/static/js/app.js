(function () {
  'use strict';

  function moeda(valor, cod) {
    if (valor === null || valor === undefined) return '—';
    try {
      return new Intl.NumberFormat('pt-BR', { style: 'currency', currency: cod || 'BRL' }).format(valor);
    } catch (e) {
      return String(valor);
    }
  }

  function dataHora(iso) {
    try {
      return new Date(iso).toLocaleString('pt-BR');
    } catch (e) {
      return iso;
    }
  }

  function el(tag, attrs, filhos) {
    var node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === 'text') node.textContent = attrs[k];
      else if (k === 'html') node.innerHTML = attrs[k];
      else node.setAttribute(k, attrs[k]);
    });
    (filhos || []).forEach(function (f) { node.appendChild(f); });
    return node;
  }

  function nivelClasse(nivel) {
    return 'lvl lvl-' + nivel;
  }

  var ICONE_VAZIO = '<svg class="empty-ic" viewBox="0 0 40 40" aria-hidden="true">' +
    '<circle cx="20" cy="20" r="13"/><circle cx="20" cy="20" r="4.5"/>' +
    '<line x1="20" y1="3" x2="20" y2="8"/><line x1="20" y1="32" x2="20" y2="37"/>' +
    '<line x1="3" y1="20" x2="8" y2="20"/><line x1="32" y1="20" x2="37" y2="20"/></svg>';

  function blocoVazio(titulo, descricao) {
    var div = el('div', { class: 'empty' });
    div.innerHTML = ICONE_VAZIO;
    div.appendChild(el('b', { text: titulo }));
    div.appendChild(el('p', { text: descricao }));
    return div;
  }

  // ---------------- Sidebar retrátil ----------------
  var consoleBody = document.getElementById('console-body');
  var sideToggle = document.getElementById('side-toggle');
  var CHAVE_SIDEBAR = 'orbita_sidebar_recolhida';

  function aplicarEstadoSidebar(recolhida) {
    consoleBody.classList.toggle('collapsed', recolhida);
    sideToggle.setAttribute('aria-expanded', recolhida ? 'false' : 'true');
    sideToggle.setAttribute('aria-label', recolhida ? 'Expandir menu lateral' : 'Recolher menu lateral');
  }
  if (sideToggle) {
    var recolhidaSalva = false;
    try { recolhidaSalva = localStorage.getItem(CHAVE_SIDEBAR) === '1'; } catch (e) { /* sem storage disponível */ }
    aplicarEstadoSidebar(recolhidaSalva);

    sideToggle.addEventListener('click', function () {
      var recolhida = !consoleBody.classList.contains('collapsed');
      aplicarEstadoSidebar(recolhida);
      try { localStorage.setItem(CHAVE_SIDEBAR, recolhida ? '1' : '0'); } catch (e) { /* sem storage disponível */ }
    });
  }

  // ---------------- Navegação (sidebar real, um único console) ----------------
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.nav-item[data-screen]'));
  var carregadas = {};

  function ativarTela(nomeTela) {
    if (carregadas[nomeTela]) return;
    carregadas[nomeTela] = true;
    if (nomeTela === 's1') carregarPortfolio();
    if (nomeTela === 's2') carregarCliente('drone-experience');
    if (nomeTela === 's3') carregarAprovacoes();
    if (nomeTela === 's5') carregarAuditoria();
  }

  tabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      tabs.forEach(function (t) {
        var on = (t === tab);
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        var screen = document.getElementById(t.dataset.screen);
        if (screen) screen.hidden = !on;
      });
      ativarTela(tab.dataset.screen);
    });
  });

  // ---------------- Tela 1: Portfólio ----------------
  function carregarPortfolio() {
    var alvo = document.getElementById('portfolio-tabela');
    fetch('/api/portfolio').then(function (r) { return r.json(); }).then(function (dados) {
      var clientes = dados.clientes || [];
      if (clientes.length === 0) {
        alvo.innerHTML = '';
        alvo.appendChild(blocoVazio(
          'Nenhum Client Pack encontrado',
          'Verifique client_packs/ — deveria existir ao menos drone-experience/.'
        ));
        return;
      }
      var wrap = el('div', { class: 'tbl-wrap' });
      var tabela = el('table', {});
      var thead = el('thead', {}, [el('tr', {}, [
        el('th', { text: 'Cliente' }), el('th', { text: 'Nicho' }),
        el('th', { text: 'Teto diário' }), el('th', { text: 'Teto mensal' }),
        el('th', { text: 'CPL alvo' }), el('th', { text: 'Desempenho' }),
      ])]);
      var tbody = el('tbody', {});
      clientes.forEach(function (c) {
        var tr = el('tr', {}, [
          el('td', { html: '<b>' + c.nome + '</b>' }),
          el('td', { text: c.nicho || '—' }),
          el('td', { class: 'num', text: moeda(c.teto_gasto_diario, c.moeda) }),
          el('td', { class: 'num', text: moeda(c.teto_gasto_mensal, c.moeda) }),
          el('td', { class: 'num', text: moeda(c.cpl_maximo_aceitavel, c.moeda) }),
          el('td', { text: c.desempenho && !c.desempenho.disponivel ? 'sem dado real ainda' : '—' }),
        ]);
        tbody.appendChild(tr);
      });
      tabela.appendChild(thead);
      tabela.appendChild(tbody);
      wrap.appendChild(tabela);
      alvo.innerHTML = '';
      alvo.appendChild(wrap);
    }).catch(function (erro) {
      alvo.innerHTML = '';
      alvo.appendChild(blocoVazio('Não foi possível carregar o portfólio', String(erro)));
    });
  }

  // ---------------- Tela 2: Painel do cliente ----------------
  function carregarCliente(clienteId) {
    var cabecalho = document.getElementById('cliente-cabecalho');
    fetch('/api/portfolio/' + encodeURIComponent(clienteId)).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (c) {
      cabecalho.innerHTML = '';
      cabecalho.appendChild(el('h3', { text: c.nome }));
      cabecalho.appendChild(el('p', {
        class: 'sub',
        text: (c.nicho || '') + ' · teto diário ' + moeda(c.teto_gasto_diario, c.moeda) +
              ' · teto mensal ' + moeda(c.teto_gasto_mensal, c.moeda),
      }));
    }).catch(function (erro) {
      cabecalho.innerHTML = '';
      cabecalho.appendChild(el('p', { class: 'sub', text: 'Erro ao carregar cliente: ' + erro }));
    });
  }

  var formGuardrail = document.getElementById('form-guardrail');
  if (formGuardrail) {
    formGuardrail.addEventListener('submit', function (e) {
      e.preventDefault();
      var dados = new FormData(formGuardrail);
      var payload = {
        agente: dados.get('agente'),
        tipo_acao: dados.get('tipo_acao'),
        valor: parseFloat(dados.get('valor') || '0'),
        motivo: dados.get('motivo') || '',
        dado_origem: 'Teste manual via painel do cliente',
        cliente_id: 'drone-experience',
      };
      var resultado = document.getElementById('resultado-guardrail');
      resultado.hidden = false;
      resultado.innerHTML = '';
      resultado.appendChild(el('p', { class: 'muted', text: 'Avaliando…' }));

      fetch('/api/avaliar-acao', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      }).then(function (r) {
        if (!r.ok) return r.json().then(function (err) { throw new Error(err.detail || ('HTTP ' + r.status)); });
        return r.json();
      }).then(function (registro) {
        resultado.innerHTML = '';
        var cabecalho = el('div', { class: 'rg-head' }, [
          el('span', { class: nivelClasse(registro.nivel_base) }, [
            el('i', {}), document.createTextNode(registro.status.toUpperCase().replace('_', ' ')),
          ]),
        ]);
        resultado.appendChild(cabecalho);
        resultado.appendChild(el('p', { text: registro.motivo_decisao }));
        carregadas.s3 = false; carregadas.s5 = false; // força recarregar na próxima visita
        carregarMetricas(); // atualiza badges/sparkline da sidebar e o chip da topbar na hora
      }).catch(function (erro) {
        resultado.innerHTML = '';
        resultado.appendChild(el('p', { text: 'Erro: ' + erro.message }));
      });
    });
  }

  // Renderiza uma lista de registros do log de governança (aprovações pendentes ou
  // auditoria completa) — mesmo formato de linha nas duas telas, então fica num só lugar.
  function renderizarListaDeLog(alvo, registros, tituloVazio, descricaoVazia) {
    if (registros.length === 0) {
      alvo.innerHTML = '';
      alvo.appendChild(blocoVazio(tituloVazio, descricaoVazia));
      return;
    }
    var log = el('div', { class: 'log' });
    registros.forEach(function (r) {
      log.appendChild(el('div', { class: 'log-row' }, [
        el('span', { class: 'ts', text: dataHora(r.timestamp) }),
        el('span', { class: 'ag', text: r.agente }),
        el('span', { class: 'why', text: r.tipo_acao + ' — ' + r.motivo_decisao }),
        el('span', { class: nivelClasse(r.nivel_base) }, [el('i', {})]),
      ]));
    });
    alvo.innerHTML = '';
    alvo.appendChild(log);
  }

  // ---------------- Tela 3: Fila de aprovações ----------------
  function carregarAprovacoes() {
    var alvo = document.getElementById('aprovacoes-lista');
    fetch('/api/aprovacoes').then(function (r) { return r.json(); }).then(function (dados) {
      renderizarListaDeLog(
        alvo, dados.pendentes || [],
        'Nenhuma ação pendente',
        'Nada foi processado pelo guardrail ainda. Teste em "Drone Experience" para ver um registro real aqui.'
      );
    }).catch(function (erro) {
      alvo.innerHTML = '';
      alvo.appendChild(blocoVazio('Erro', String(erro)));
    });
  }

  // ---------------- Tela 5: Auditoria ----------------
  function carregarAuditoria() {
    var alvo = document.getElementById('auditoria-log');
    fetch('/api/auditoria').then(function (r) { return r.json(); }).then(function (dados) {
      renderizarListaDeLog(
        alvo, dados.registros || [],
        'Nenhuma ação registrada ainda',
        'data/action_log.jsonl está vazio — normal, nenhuma execução real aconteceu até agora.'
      );
    }).catch(function (erro) {
      alvo.innerHTML = '';
      alvo.appendChild(blocoVazio('Erro', String(erro)));
    });
  }

  ativarTela('s1');

  // ---------------- Métricas da sidebar/topbar (real, via data/action_log.jsonl) ----------------
  function renderSparkline(container, serie) {
    if (!container) return;
    container.innerHTML = '';
    var max = Math.max.apply(null, serie.concat([1])); // nunca zero, evita divisão por zero
    serie.forEach(function (v) {
      var alturaPct = v > 0 ? Math.max(18, Math.round((v / max) * 100)) : 10;
      var barra = document.createElement('i');
      barra.style.height = alturaPct + '%';
      if (v > 0) barra.className = 'on';
      container.appendChild(barra);
    });
  }

  function carregarMetricas() {
    fetch('/api/metricas').then(function (r) { return r.json(); }).then(function (m) {
      var badgeAprovacoes = document.getElementById('badge-aprovacoes');
      var badgeAuditoria = document.getElementById('badge-auditoria');
      var valorCampanhas = document.getElementById('valor-campanhas');
      var spark = document.getElementById('spark-atividade');
      if (badgeAprovacoes) badgeAprovacoes.textContent = m.aprovacoes_pendentes;
      if (badgeAuditoria) badgeAuditoria.textContent = m.acoes_totais;
      if (valorCampanhas) valorCampanhas.textContent = m.campanhas_em_orbita;
      renderSparkline(spark, m.serie_7_dias || []);
    }).catch(function () {
      // Sidebar/topbar continuam com "–" em vez de travar a página por causa de uma métrica secundária.
    });
  }
  carregarMetricas();

  // ---------------- Órbita Chat (interface do Conselho) ----------------
  var fab = document.getElementById('council-fab');
  var drawer = document.getElementById('council-drawer');
  var closeBtn = document.getElementById('council-close');
  var form = document.getElementById('council-form');
  var input = document.getElementById('council-input');
  var sendBtn = document.getElementById('council-send');
  var log = document.getElementById('council-log');

  function abrirConselho() {
    drawer.hidden = false;
    fab.setAttribute('aria-expanded', 'true');
    input.focus();
  }
  function fecharConselho() {
    drawer.hidden = true;
    fab.setAttribute('aria-expanded', 'false');
    fab.focus();
  }
  fab.addEventListener('click', function () { drawer.hidden ? abrirConselho() : fecharConselho(); });
  closeBtn.addEventListener('click', fecharConselho);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !drawer.hidden) fecharConselho();
  });

  function relatorioCard(r, classeExtra) {
    return el('div', { class: 'council-report' + (classeExtra ? ' ' + classeExtra : '') }, [
      el('div', { class: 'council-report-head', html: '<span aria-hidden="true">' + r.icone + '</span>' + r.titulo }),
      el('p', { text: r.texto }),
    ]);
  }

  var TIMEOUT_CHAT_MS = 90000; // 6 chamadas sequenciais (5 conselheiros + veredicto) podem levar dezenas de segundos

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var texto = input.value.trim();
    if (!texto) return;

    log.appendChild(el('div', { class: 'council-msg council-msg-user' }, [el('p', { text: texto })]));
    input.value = '';
    sendBtn.disabled = true;
    input.disabled = true;

    var pensando = el('div', { class: 'council-msg council-msg-bot', id: 'council-pensando' }, [
      el('div', { class: 'council-report council-thinking' }, [
        el('p', { class: 'muted', text: 'Convocando os 5 conselheiros + veredicto — pode levar até um minuto…' }),
      ]),
    ]);
    log.appendChild(pensando);
    log.scrollTop = log.scrollHeight;

    var controlador = new AbortController();
    var idTimeout = setTimeout(function () { controlador.abort(); }, TIMEOUT_CHAT_MS);

    fetch('/api/conselho', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ pergunta: texto }),
      signal: controlador.signal,
    }).then(function (r) { return r.json(); }).then(function (resp) {
      pensando.remove();
      var msgBot = el('div', { class: 'council-msg council-msg-bot' });
      if (resp.mock) {
        msgBot.appendChild(el('span', { class: 'council-mock-badge', text: 'Exemplo · sem GEMINI_API_KEY' }));
      }
      (resp.relatorios || []).forEach(function (r2) { msgBot.appendChild(relatorioCard(r2)); });
      if (resp.veredicto) msgBot.appendChild(relatorioCard(resp.veredicto, 'council-verdict'));
      log.appendChild(msgBot);
      log.scrollTop = log.scrollHeight;
    }).catch(function (erro) {
      pensando.remove();
      var mensagemErro = erro.name === 'AbortError'
        ? 'O Órbita Chat demorou demais para responder (mais de ' + Math.round(TIMEOUT_CHAT_MS / 1000) +
          's) e a espera foi cancelada. Verifique o terminal onde o servidor está rodando — normalmente é rede/proxy bloqueando a chamada ao Gemini, ou a chave em GEMINI_API_KEY inválida.'
        : 'Erro ao falar com o Órbita Chat: ' + erro;
      log.appendChild(el('div', { class: 'council-msg council-msg-bot' }, [
        el('div', { class: 'council-report' }, [el('p', { text: mensagemErro })]),
      ]));
      log.scrollTop = log.scrollHeight;
    }).finally(function () {
      clearTimeout(idTimeout);
      sendBtn.disabled = false;
      input.disabled = false;
      input.focus();
    });
  });
})();
