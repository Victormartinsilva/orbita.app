"""Serviço que responde ao chat do Conselho na aplicação real.

Ponto importante de arquitetura: os subagentes `.claude/agents/conselho-*.md` são uma
funcionalidade do Claude Code (invocados pela ferramenta Agent dentro de uma sessão) —
um backend FastAPI não consegue chamá-los diretamente. Este serviço reaproveita o TEXTO
das personas já escrito nesses arquivos (a fonte de verdade continua sendo eles) e o
envia como system prompt para a API do Gemini, que é quem responde de fato aqui.

Se `GEMINI_API_KEY` não estiver configurada (ou a chamada falhar), o serviço cai para uma
resposta de exemplo (`mock=True`) em vez de fingir uma resposta real — mesma regra 8 do
projeto (dado insuficiente se declara, não se inventa) aplicada à própria aplicação.

Cada chamada recebe DOIS contextos: a base de conhecimento do próprio projeto
(`conselho/base-de-conhecimento/`) e o Client Pack do cliente ativo
(`client_packs/<cliente>/`, hoje só `drone-experience/`) — que inclui o mapeamento real do
negócio (nichos atendidos, tom de voz, clientes reais). Isso permite ao Órbita Chat responder
tanto perguntas sobre o projeto ("por que essa arquitetura?") quanto sobre o negócio real do
cliente ("quais nichos a Drone Experience atende?").
"""
from __future__ import annotations

import os
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
AGENTES_DIR = RAIZ / ".claude" / "agents"
KB_DIR = RAIZ / "conselho" / "base-de-conhecimento"
CLIENT_PACKS_DIR = RAIZ / "client_packs"
CLIENTE_ATIVO = "drone-experience"  # até existir seleção real de cliente na aplicação

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")


@dataclass
class Relatorio:
    agente: str
    titulo: str
    icone: str
    texto: str


CONSELHEIROS = [
    ("contrario", "⚔️", "Contrário", "conselho-contrario.md"),
    ("primeiros_principios", "🔬", "Primeiros Princípios", "conselho-primeiros-principios.md"),
    ("expansionista", "🚀", "Expansionista", "conselho-expansionista.md"),
    ("outsider", "👁️", "Outsider", "conselho-outsider.md"),
    ("executor", "⚡", "Executor", "conselho-executor.md"),
]
PRESIDENTE = ("presidente", "🏆", "Veredicto", "conselho-presidente.md")


def _corpo_do_agente(nome_arquivo: str) -> str:
    """Lê um arquivo .claude/agents/conselho-*.md e retorna o corpo (sem o frontmatter YAML)."""
    caminho = AGENTES_DIR / nome_arquivo
    texto = caminho.read_text(encoding="utf-8")
    partes = texto.split("---", 2)
    return partes[2].strip() if len(partes) >= 3 else texto.strip()


def _base_de_conhecimento() -> str:
    """Concatena toda a base de conhecimento do Conselho — pequena o suficiente (~30KB)
    para caber inteira no contexto de cada chamada, sem precisar de busca seletiva."""
    arquivos = sorted(KB_DIR.glob("*.md"))
    blocos = [f"### {arquivo.name}\n\n{arquivo.read_text(encoding='utf-8')}" for arquivo in arquivos]
    return "\n\n---\n\n".join(blocos)


def _conhecimento_do_cliente(cliente_id: str = CLIENTE_ATIVO) -> str:
    """Concatena o Client Pack do cliente ativo (identidade, metas e o mapeamento real do
    negócio) — para o Órbita Chat também responder perguntas sobre a Drone Experience de
    verdade (nichos atendidos, tom de voz, clientes reais), não só sobre a arquitetura do
    projeto. Fonte: client_packs/<cliente_id>/*.yaml e *.md."""
    pasta = CLIENT_PACKS_DIR / cliente_id
    if not pasta.exists():
        return ""
    arquivos = sorted(pasta.glob("*.yaml")) + sorted(pasta.glob("*.md"))
    blocos = [
        f"### client_packs/{cliente_id}/{arquivo.name}\n\n{arquivo.read_text(encoding='utf-8')}"
        for arquivo in arquivos
    ]
    return "\n\n---\n\n".join(blocos)


def _mock(pergunta: str) -> dict:
    """Resposta de exemplo, usada quando não há GEMINI_API_KEY configurada ou a chamada falha."""
    exemplos = {
        "contrario": "Sem uma chave de API configurada, esta é uma resposta de exemplo — não uma "
                     "análise real da sua pergunta. Configure GEMINI_API_KEY para respostas de verdade.",
        "primeiros_principios": "Fato atômico: o backend ainda não tem credencial de LLM configurada "
                                 "nesta instância, então nada aqui reflete raciocínio real sobre a pergunta.",
        "expansionista": "Quando a chave estiver configurada, esta mesma pergunta pode ser reaproveitada "
                          "para calibrar o prompt de cada conselheiro com casos reais.",
        "outsider": "Um chat que responde sem nenhum modelo por trás é só um formulário — é isso que "
                    "está acontecendo agora, de propósito, até GEMINI_API_KEY existir.",
        "executor": "Ação real: gere uma chave em aistudio.google.com/apikey, coloque em .env como "
                    "GEMINI_API_KEY=... e reinicie o servidor.",
    }
    relatorios = [
        Relatorio(agente=chave, titulo=titulo, icone=icone, texto=exemplos[chave])
        for chave, icone, titulo, _ in CONSELHEIROS
    ]
    veredicto = Relatorio(
        agente="presidente",
        titulo="Veredicto",
        icone="🏆",
        texto="Isto é uma resposta de exemplo (modo mock) — nenhuma das 5 perspectivas acima "
              "analisou sua pergunta de verdade. Configure GEMINI_API_KEY para respostas reais.",
    )
    return {
        "pergunta": pergunta,
        "mock": True,
        "relatorios": [r.__dict__ for r in relatorios],
        "veredicto": veredicto.__dict__,
    }


TIMEOUT_GEMINI_MS = 25_000  # 25s por chamada — sem isso, uma rede/proxy travado deixa o chat pendurado para sempre


def _chamar_gemini(system_prompt: str, pergunta: str) -> str:
    from google import genai
    from google.genai import types

    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"],
        http_options=types.HttpOptions(timeout=TIMEOUT_GEMINI_MS),
    )
    resposta = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=pergunta,
        config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0.6),
    )
    return (resposta.text or "").strip()


def perguntar(pergunta: str) -> dict:
    """Convoca os 5 conselheiros + presidente sobre `pergunta`. Cai em modo mock (honesto,
    rotulado como tal) se GEMINI_API_KEY não existir ou qualquer chamada falhar."""
    if not os.environ.get("GEMINI_API_KEY"):
        return _mock(pergunta)

    contexto_kb = _base_de_conhecimento()
    contexto_cliente = _conhecimento_do_cliente()
    contexto_completo = (
        "CONHECIMENTO DE NEGÓCIO DO CLIENTE ATIVO (Drone Experience — dado real, mapeado do "
        f"Instagram):\n\n{contexto_cliente}\n\n=====\n\n"
        f"BASE DE CONHECIMENTO DO PROJETO (arquitetura, decisões, roadmap):\n\n{contexto_kb}"
    )

    def _consultar_conselheiro(conselheiro: tuple[str, str, str, str]) -> Relatorio:
        chave, icone, titulo, arquivo = conselheiro
        persona = _corpo_do_agente(arquivo)
        system_prompt = (
            f"{persona}\n\n"
            "---\n\n"
            "Leia o conhecimento abaixo antes de responder — inclui tanto o negócio real da "
            "Drone Experience (nichos atendidos, tom de voz, clientes) quanto o projeto em si "
            "(arquitetura, decisões, roadmap). Cite a fonte quando usar algo específico dela.\n\n"
            f"{contexto_completo}"
        )
        texto = _chamar_gemini(system_prompt, pergunta)
        return Relatorio(agente=chave, titulo=titulo, icone=icone, texto=texto)

    try:
        # Os 5 conselheiros são independentes entre si (só o presidente depende dos 5) —
        # chamá-los em paralelo evita empilhar 5 chamadas sequenciais ao Gemini, que podiam
        # somar dezenas de segundos e estourar o timeout do cliente (ver TIMEOUT_CHAT_MS em
        # app/static/js/app.js). executor.map preserva a ordem de CONSELHEIROS no resultado.
        with ThreadPoolExecutor(max_workers=len(CONSELHEIROS)) as executor:
            relatorios: list[Relatorio] = list(executor.map(_consultar_conselheiro, CONSELHEIROS))

        persona_presidente = _corpo_do_agente(PRESIDENTE[3])
        relatorios_formatados = "\n\n".join(
            f"{r.icone} {r.titulo}:\n{r.texto}" for r in relatorios
        )
        prompt_presidente = (
            f"Pergunta original do usuário: {pergunta}\n\n"
            f"Os 5 relatórios recebidos:\n\n{relatorios_formatados}"
        )
        system_prompt_presidente = f"{persona_presidente}\n\n---\n\n{contexto_completo}"
        texto_veredicto = _chamar_gemini(system_prompt_presidente, prompt_presidente)

        return {
            "pergunta": pergunta,
            "mock": False,
            "relatorios": [r.__dict__ for r in relatorios],
            "veredicto": {
                "agente": "presidente", "titulo": "Veredicto", "icone": "🏆", "texto": texto_veredicto,
            },
        }
    except Exception as erro:  # falha de API, quota, rede, chave inválida etc.
        resultado_mock = _mock(pergunta)
        resultado_mock["erro"] = f"{type(erro).__name__}: {erro}"
        return resultado_mock
