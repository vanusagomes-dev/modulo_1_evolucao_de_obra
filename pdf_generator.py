# ===============================================================
# MÓDULO 1 - Evolução de Obra 
# Arquivo: GERADOR DE RELATÓRIO PDF
# Autora: Vanusagomes-dev
# Data: 07/09/2026
# ===============================================================

from html import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.graphics.shapes import Drawing, Line, Circle, String, Rect
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


def formatar_brl(valor):
    """Formata valores monetários no padrão brasileiro."""
    return (
        f"{float(valor):,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# ===============================================================
# GRÁFICO DA LINHA DO TEMPO
# ===============================================================

def criar_grafico_timeline(cronograma, largura_total, altura_total=82):
    """Desenha todos os pontos e identifica os meses de referência."""
    desenho = Drawing(largura_total, altura_total)
    desenho.hAlign = "CENTER"

    desenho.add(
        Rect(
            0,
            0,
            largura_total,
            altura_total,
            fillColor=colors.HexColor("#F8FAFC"),
            strokeColor=colors.HexColor("#CBD5E0"),
            strokeWidth=0.6,
            rx=6,
            ry=6,
        )
    )

    desenho.add(
        String(
            16,
            altura_total - 19,
            "Linha do Tempo • Evolução Física e Meses Simulados",
            fontName="Helvetica-Bold",
            fontSize=9,
            fillColor=colors.HexColor("#005CA9"),
        )
    )

    total_meses = len(cronograma)

    if total_meses == 0:
        return desenho

    margem_interna = 28
    inicio_x = margem_interna
    fim_x = largura_total - margem_interna
    linha_y = 34

    espacamento_x = (
        (fim_x - inicio_x) / (total_meses - 1)
        if total_meses > 1
        else 0
    )

    desenho.add(
        Line(
            inicio_x,
            linha_y,
            fim_x,
            linha_y,
            strokeColor=colors.HexColor("#005CA9"),
            strokeWidth=1.8,
        )
    )

    if total_meses <= 8:
        meses_identificados = set(range(1, total_meses + 1))
    else:
        meses_identificados = {1}
        meses_identificados.update(range(6, total_meses + 1, 6))
        meses_identificados.add(total_meses)

    for indice, item in enumerate(cronograma, start=1):

        x = (
            inicio_x + (indice - 1) * espacamento_x
            if total_meses > 1
            else largura_total / 2
        )

        desenho.add(
            Circle(
                x,
                linha_y,
                3.2,
                fillColor=colors.HexColor("#FF6600"),
                strokeColor=colors.white,
                strokeWidth=0.8,
            )
        )

        if indice not in meses_identificados:
            continue

        nome_mes = item.get(
            "nome_mes",
            f"Mês {indice:02d}"
        )

        percentual = str(
            item.get("progresso_pct_fmt", "0%")
        )

        desenho.add(
            String(
                x,
                linha_y + 10,
                percentual,
                fontName="Helvetica-Bold",
                fontSize=7.1,
                fillColor=colors.HexColor("#005CA9"),
                textAnchor="middle",
            )
        )

        desenho.add(
            String(
                x,
                linha_y - 15,
                nome_mes,
                fontName="Helvetica-Bold",
                fontSize=7.0,
                fillColor=colors.HexColor("#2D3748"),
                textAnchor="middle",
            )
        )

    return desenho


# ===============================================================
# GERAÇÃO DO PDF
# ===============================================================

def gerar_pdf_evolucao(
    resultado,
    nome_cliente,
    nome_arquivo="evolucao_obra_cliente.pdf",
):
    """Gera o relatório em A4 paisagem e grava no caminho informado."""

    margem_horizontal = 28
    margem_vertical = 14

    doc = SimpleDocTemplate(
        str(nome_arquivo),
        pagesize=landscape(A4),
        rightMargin=margem_horizontal,
        leftMargin=margem_horizontal,
        topMargin=margem_vertical,
        bottomMargin=margem_vertical,
        title="Simulação de Evolução de Obra",
        author="Vanusa P. Gomes",
    )

    largura_util = doc.width
    elementos = []
    styles = getSampleStyleSheet()

    cor_primaria = colors.HexColor("#005CA9")
    cor_texto = colors.HexColor("#2D3748")

    # Estilo do título.
    estilo_titulo = ParagraphStyle(
        "TituloPDF",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=16,
        textColor=cor_primaria,
        alignment=1,
        spaceBefore=0,
        spaceAfter=3,
    )

    # Estilo das informações do cliente e do financiamento.
    estilo_informacao = ParagraphStyle(
        "InformacaoPDF",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.7,
        leading=9.0,
        textColor=cor_texto,
        alignment=0,
        spaceBefore=0,
        spaceAfter=1,
    )

    estilo_identificacao = ParagraphStyle(
        "IdentificacaoProfissional",
        parent=estilo_informacao,
        alignment=1,
        fontName="Helvetica-Bold",
    )

    estilo_observacao = ParagraphStyle(
        "ObservacaoPDF",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=6.8,
        leading=8,
        textColor=colors.HexColor("#4A5568"),
        alignment=1,
        spaceBefore=3,
        spaceAfter=0,
    )

    # Título do relatório.
    modulo = escape(
        str(
            resultado.get(
                "modulo",
                "SIMULAÇÃO DA EVOLUÇÃO DE OBRA"
            )
        )
    )

    elementos.append(
        Paragraph(
            f"<b>{modulo}</b>",
            estilo_titulo
        )
    )

    # Identificação profissional centralizada em uma única linha.
    elementos.append(
        Paragraph(
            "Vanusa P. Gomes | Especialista em Vendas de Apartamentos em São Paulo | "
            "WhatsApp: (11) 93333-0164 | CRECI 264927-F",
            estilo_identificacao,
        )
    )

    # Informações do cliente.
    nome_cliente_seguro = escape(
        str(nome_cliente or "Cliente")
    )

    telefone = escape(
        str(
            resultado.get(
                "telefone_cliente",
                ""
            ) or "Não informado"
        )
    )

    email = escape(
        str(
            resultado.get(
                "email_cliente",
                ""
            ) or "Não informado"
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Cliente:</b> {nome_cliente_seguro} | "
            f"<b>Telefone:</b> {telefone} | <b>E-mail:</b> {email}",
            estilo_informacao,
        )
    )

    valor_financiamento_fmt = resultado.get(
        "valor_financiamento_fmt"
    )

    if not valor_financiamento_fmt:
        valor_financiamento_fmt = "R$ " + formatar_brl(
            resultado.get("valor_financiamento", 0)
        )

    parcela_futura_fmt = resultado.get(
        "parcela_futura_pos_obras_fmt"
    )

    if not parcela_futura_fmt:
        parcela_futura_fmt = "R$ " + formatar_brl(
            resultado.get("parcela_futura_pos_obras", 0)
        )

    sistema = escape(
        str(resultado.get("sistema_amortizacao", "PRICE"))
    )

    taxa = escape(
        str(resultado.get("taxa_anual_formatada", "Não informada"))
    )

    prazo = escape(
        str(resultado.get("prazo_meses", "Não informado"))
    )

    meses_obra = escape(
        str(resultado.get("meses_obra", "Não informado"))
    )

    evolucao_total = escape(
        str(resultado.get("percentual_evolucao_total", "Não informado"))
    )

    elementos.append(
        Paragraph(
            f"<b>Financiamento:</b> {escape(str(valor_financiamento_fmt))} | "
            f"<b>Parcela/Base:</b> {escape(str(parcela_futura_fmt))} | "
            f"<b>Sistema:</b> {sistema} | <b>Taxa anual:</b> {taxa} | "
            f"<b>Prazo:</b> {prazo} meses | <b>Prazo da obra:</b> {meses_obra} meses | "
            f"<b>Evolução total:</b> {evolucao_total}",
            estilo_informacao,
        )
    )

    elementos.append(
        Spacer(1, 2)
    )

    # Linha do tempo e tabela utilizam a mesma largura útil da página.
    cronograma = resultado.get(
        "cronograma_mensal",
        []
    )

    elementos.append(
        criar_grafico_timeline(
            cronograma,
            largura_util
        )
    )

    elementos.append(
        Spacer(1, 2)
    )

    # Monta a tabela mensal.
    dados_tabela = [[
        "Mês / Período",
        "Evolução Física Estimada",
        "Valor da Parcela de Evolução a Pagar (Caixa)",
    ]]

    for mes in cronograma:

        dados_tabela.append([
            escape(str(mes.get("nome_mes", ""))),
            escape(str(mes.get("progresso_pct_fmt", "0%"))),
            escape(str(mes.get("valor_encargo_cliente_fmt", "R$ 0,00"))),
        ])

    tabela = Table(
        dados_tabela,
        colWidths=[
            largura_util * 0.17,
            largura_util * 0.25,
            largura_util * 0.58,
        ],
        rowHeights=[16] + [10.0] * len(cronograma),
        repeatRows=1,
        hAlign="CENTER",
    )

    tabela.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), cor_primaria),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 7.1),

            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
            ("TEXTCOLOR", (0, 1), (-1, -1), cor_texto),
            ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, -1), 7.2),

            ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E0")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("ALIGN", (2, 1), (2, -1), "RIGHT"),

            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 0.4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 0.4),
        ])
    )

    elementos.append(tabela)

    observacao = escape(
        str(resultado.get("observacao", ""))
    )

    if observacao:
        elementos.append(
            Paragraph(
                observacao,
                estilo_observacao
            )
        )

    doc.build(elementos)

    return str(nome_arquivo)

