# ===============================================================
# MÓDULO 1: APLICAÇÃO WEB PRINCIPAL - EVOLUÇÃO DE OBRA
# Autora: Vanusagomes-dev 
# Arquivo: App.py
# Data: 09/09/2026
# ===============================================================

from flask import Flask, render_template, request, send_file, session
from pathlib import Path
import os
from pdf_generator import gerar_pdf_evolucao
import math
import re


app = Flask(__name__)

# Usa SECRET_KEY configurada no ambiente; gera uma chave temporária se não existir.
# Sem SECRET_KEY fixa, as sessões anteriores expiram quando o servidor reinicia.
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)

BASE_DIR = Path(__file__).resolve().parent


# ===============================================================
# FUNÇÕES DE APOIO
# ===============================================================


def parse_numero_brasileiro(valor):
    """Converte números brasileiros para float."""
    if valor is None:
        return 0.0

    texto = str(valor).strip()
    texto = texto.replace("R$", "").replace("%", "").replace(" ", "")

    if not texto:
        return 0.0

    try:
        if "," in texto:
            texto = texto.replace(".", "").replace(",", ".")
        else:
            texto = texto.replace(",", ".")
        return float(texto)
    except (ValueError, TypeError):
        return 0.0


def formatar_brl(valor):
    """Formata moeda no padrão brasileiro."""
    return (
        f"{float(valor):,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def formatar_percentual(valor):
    """Formata percentual sem zeros desnecessários."""
    texto = f"{float(valor):.2f}".replace(".", ",")
    return texto.rstrip("0").rstrip(",")


def obter_meses_obra(valor, padrao=36):
    try:
        meses = int(float(str(valor).replace(",", ".")))
        return meses if meses >= 1 else padrao
    except (ValueError, TypeError):
        return padrao


def normalizar_nome_arquivo(nome):
    nome = re.sub(r"[^A-Za-z0-9À-ÿ _-]+", "", nome or "Cliente").strip()
    return nome or "Cliente"


def gerar_taxas_mensais(percentual_total, quantidade_meses):
    """
    Distribui os percentuais acumulados de forma determinística,
    com fechamento exato no percentual total informado.
    """
    meses = max(1, int(quantidade_meses))
    total = max(0.0, min(100.0, float(percentual_total)))

    if meses == 1:
        return [round(total, 2)]

    if total == 0:
        return [0.0] * meses

    pesos = []
    for i in range(1, meses + 1):
        fase = i / meses
        peso = (
            1.0
            + 0.18 * math.sin(i * 1.71)
            + 0.10 * math.cos(i * 0.83)
            + 0.06 * math.sin(i * 0.37 + 0.9)
        )
        # Mantém uma distribuição reproduzível para os mesmos parâmetros.
        _ = fase
        pesos.append(max(0.55, peso))

    soma_pesos = sum(pesos)
    incrementos = [total * peso / soma_pesos for peso in pesos]

    acumulado = []
    soma = 0.0
    for incremento in incrementos:
        soma += incremento
        acumulado.append(round(soma, 2))

    acumulado[-1] = round(total, 2)

    for i in range(1, len(acumulado)):
        if acumulado[i] <= acumulado[i - 1] and acumulado[i - 1] < total:
            acumulado[i] = round(acumulado[i - 1] + 0.01, 2)

    if acumulado[-1] > round(total, 2):
        acumulado[-1] = round(total, 2)
        for i in range(len(acumulado) - 2, -1, -1):
            acumulado[i] = min(
                acumulado[i],
                round(acumulado[i + 1] - 0.01, 2),
            )

    return acumulado


def montar_cronograma(valor_parcela_base, percentual_total, meses_obra):
    """Gera automaticamente a linha do tempo usada pela tela e pelo PDF."""
    taxas = gerar_taxas_mensais(percentual_total, meses_obra)
    cronograma = []

    for i, taxa in enumerate(taxas, start=1):
        parcela = min(
            valor_parcela_base,
            valor_parcela_base * taxa / 100.0,
        )
        cronograma.append(
            {
                "mes": i,
                "evolucao": formatar_percentual(taxa),
                "parcela": formatar_brl(parcela),
            }
        )

    return cronograma


# ===============================================================
# PRIMEIRA TELA
# ===============================================================


@app.route("/")
def index():
    return render_template("index.html")


# ===============================================================
# CÁLCULO AUTOMÁTICO + SEGUNDA TELA
# ===============================================================


@app.route("/calcular", methods=["POST"])
def calcular():
    # Recebe os dados do formulário e mantém os parâmetros da simulação na sessão.
    session["nome_cliente"] = request.form.get("nome_cliente", "").strip()

    telefone = request.form.get("telefone_cliente", "").strip()
    codigo_pais = request.form.get("codigo_pais_telefone", "+55").strip()
    telefone_completo = request.form.get("telefone_cliente_completo", "").strip()
    session["telefone_cliente"] = telefone_completo or (
        f"{codigo_pais} {telefone}" if telefone else ""
    )

    session["email_cliente"] = request.form.get("email_cliente", "").strip()
    session["valor_financiamento"] = request.form.get("valor_financiamento", "260.254,66")
    session["valor_parcela_financiamento"] = request.form.get(
        "valor_parcela_financiamento", "0,00"
    )
    session["sistema"] = request.form.get("sistema", "PRICE")
    session["taxa_anual"] = request.form.get("taxa_anual", "5.25")
    session["prazo_meses"] = request.form.get("prazo_meses", "360")

    meses_obra = obter_meses_obra(request.form.get("meses_obra", "36"), 36)
    percentual_total = parse_numero_brasileiro(
        request.form.get("percentual_evolucao_total", "100,00")
    )
    percentual_total = max(0.0, min(100.0, percentual_total))

    session["meses_obra"] = meses_obra
    session["percentual_evolucao_total"] = percentual_total

    valor_parcela_base = parse_numero_brasileiro(
        session.get("valor_parcela_financiamento", "0,00")
    )

    cronograma_dados = montar_cronograma(
        valor_parcela_base,
        percentual_total,
        meses_obra,
    )

    session["cronograma_dados"] = cronograma_dados

    return render_template(
        "resultado.html",
        nome_cliente=session["nome_cliente"],
        telefone_cliente=session.get("telefone_cliente", ""),
        email_cliente=session.get("email_cliente", ""),
        valor_financiamento=session["valor_financiamento"],
        valor_parcela_financiamento=session["valor_parcela_financiamento"],
        sistema=session["sistema"],
        taxa_anual=session["taxa_anual"],
        prazo_meses=session["prazo_meses"],
        meses_obra=meses_obra,
        percentual_evolucao_total=formatar_percentual(percentual_total),
        cronograma_dados=cronograma_dados,
    )


# ===============================================================
# GERAR PDF EXECUTIVO — A4 PAISAGEM
# ===============================================================


@app.route("/gerar_pdf")
def gerar_pdf():
    cronograma_dados = session.get("cronograma_dados", [])
    nome_cliente = session.get("nome_cliente", "Cliente")
    telefone_cliente = session.get("telefone_cliente", "")
    email_cliente = session.get("email_cliente", "")

    valor_financiamento = session.get(
        "valor_financiamento",
        "0,00"
    )

    valor_parcela_base = session.get(
        "valor_parcela_financiamento",
        "0,00"
    )

    sistema = session.get("sistema", "PRICE")
    taxa_anual = session.get("taxa_anual", "5.25")
    prazo_meses = session.get("prazo_meses", "360")

    meses_obra = obter_meses_obra(
        session.get("meses_obra", 36),
        36
    )

    percentual_total = parse_numero_brasileiro(
        session.get("percentual_evolucao_total", "100,00")
    )

    if not cronograma_dados:
        cronograma_dados = montar_cronograma(
            parse_numero_brasileiro(valor_parcela_base),
            percentual_total,
            meses_obra,
        )

    # Organiza os dados do cronograma para a geração do relatório.
    cronograma_pdf = []

    for indice, item in enumerate(cronograma_dados, start=1):
        numero_mes = int(item.get("mes", indice))
        percentual = str(item.get("evolucao", "0")).strip()

        if not percentual.endswith("%"):
            percentual = f"{percentual}%"

        cronograma_pdf.append({
            "nome_mes": f"Mês {numero_mes:02d}",
            "progresso_pct_fmt": percentual,
            "valor_encargo_cliente_fmt": f"R$ {item.get('parcela', '0,00')}",
        })

    resultado_pdf = {
        "modulo": "SIMULAÇÃO DA EVOLUÇÃO DE OBRA",
        "valor_financiamento_fmt": f"R$ {valor_financiamento}",
        "parcela_futura_pos_obras_fmt": f"R$ {valor_parcela_base}",
        "sistema_amortizacao": sistema,
        "taxa_anual_formatada": f"{str(taxa_anual).replace('.', ',')}% a.a.",
        "prazo_meses": prazo_meses,
        "meses_obra": meses_obra,
        "percentual_evolucao_total": f"{formatar_percentual(percentual_total)}%",
        "telefone_cliente": telefone_cliente,
        "email_cliente": email_cliente,
        "observacao": (
            "Este é um valor aproximado para fins de simulação. "
            "Os valores efetivamente cobrados poderão variar conforme as condições "
            "do contrato, a evolução e as liberações da obra, os encargos aplicáveis "
            "e os critérios adotados pela CAIXA. Consulte o contrato para os valores "
            "e condições efetivamente pactuados."
        ),
        "cronograma_mensal": cronograma_pdf,
    }

    caminho_pdf = BASE_DIR / "evolucao_obra_cliente.pdf"

    gerar_pdf_evolucao(
        resultado_pdf,
        nome_cliente,
        str(caminho_pdf),
    )

    return send_file(
        caminho_pdf,
        as_attachment=True,
        download_name="evolucao_obra_cliente.pdf",
        mimetype="application/pdf",
    )


# ===============================================================
# EXECUÇÃO
# ===============================================================


if __name__ == "__main__":
    app.run(debug=True)
