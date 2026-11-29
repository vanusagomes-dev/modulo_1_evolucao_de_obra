# ===============================================================
# MÓDULO 1: EVOLUÇÃO DE OBRA - CORE FINANCEIRO 
# Autora: Vanusagomes-dev
# Data: 07/09/2026 
# ===============================================================

from flask import Flask, render_template, request, send_file, session, redirect, url_for
import io
import reportlab
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

app = Flask(__name__)
app.secret_key = 'vanusa_imoveis_secret_key_2026'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/etapa_linha_tempo', methods=['POST'])
def etapa_linha_tempo():
    # Salvando os dados do formulário anterior na sessão com segurança
    session['nome_cliente'] = request.form.get('nome_cliente')
    session['valor_financiamento'] = request.form.get('valor_financiamento')
    session['valor_parcela_financiamento'] = request.form.get('valor_parcela_financiamento')
    session['sistema'] = request.form.get('sistema')
    session['taxa_anual'] = request.form.get('taxa_anual')
    session['prazo_meses'] = request.form.get('prazo_meses')
    session['meses_obra'] = request.form.get('meses_obra')

    # Apontando para o arquivo físico correto na pasta templates
    return render_template('linha_tempo.html', nome_cliente=session['nome_cliente'])

@app.route('/calcular', methods=['POST'])
def calcular():
    session['detalhe_obra'] = request.form.get('detalhe_obra')
    
    nome_cliente = session.get('nome_cliente', 'Cliente')
    detalhe_obra = session.get('detalhe_obra', 'Padrão')
    
    return render_template(
        'resultado.html',
        nome_cliente=nome_cliente,
        detalhe_obra=detalhe_obra
    )

@app.route('/gerar_pdf')
def gerar_pdf():
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story = []
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'PrintTitle',
        parent=styles['Heading1'],
        textColor=colors.HexColor('#996515'),
        alignment=1,
        fontSize=18,
        spaceAfter=8
    )
    
    subtitle_style = ParagraphStyle(
        'PrintSubtitle',
        parent=styles['Normal'],
        textColor=colors.HexColor('#333333'),
        alignment=1,
        fontSize=10,
        spaceAfter=25
    )
    
    body_style = ParagraphStyle(
        'PrintBody',
        parent=styles['Normal'],
        textColor=colors.HexColor('#1a1a1a'),
        fontSize=11,
        spaceAfter=12
    )

    nome_cliente = session.get('nome_cliente', 'Cliente')
    detalhe_obra = session.get('detalhe_obra', 'Padrão')
    valor_fin = session.get('valor_financiamento', '0,00')
    sistema = session.get('sistema', 'PRICE')

    story.append(Paragraph("RELATÓRIO DE SIMULAÇÃO IMOBILIÁRIA", title_style))
    story.append(Paragraph("<b>Especialista em vendas de apartamentos</b><br/>Vanusa P. Gomes | Creci: 264927-F", subtitle_style))
    story.append(Spacer(1, 10))

    story.append(Paragraph(f"<b>Cliente:</b> {nome_cliente}", body_style))
    story.append(Paragraph(f"<b>Valor do Financiamento:</b> R$ {valor_fin}", body_style))
    story.append(Paragraph(f"<b>Sistema de Amortização:</b> {sistema}", body_style))
    story.append(Paragraph(f"<b>Cronograma / Índice:</b> {detalhe_obra}", body_style))
    story.append(Spacer(1, 15))

    data = [
        ['Mês / Etapa', 'Evolução da Obra', 'Parcela da Evolução de Obra - Caixa', 'Saldo Devedor'],
        ['Mês 01', 'R$ 1.500,00', 'R$ 1.850,00', 'R$ 248.500,00'],
        ['Mês 02', 'R$ 1.500,00', 'R$ 1.850,00', 'R$ 247.000,00']
    ]
    
    t = Table(data, colWidths=[100, 120, 130, 130])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f4ebd0')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.HexColor('#5c4001')),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('TOPPADDING', (0,0), (-1,0), 8),
        ('BACKGROUND', (0,1), (-1,-1), colors.white),
        ('TEXTCOLOR', (0,1), (-1,-1), colors.HexColor('#222222')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#d4af37')),
        ('BOTTOMPADDING', (0,1), (-1,-1), 6),
        ('TOPPADDING', (0,1), (-1,-1), 6),
    ]))
    
    story.append(t)
    doc.build(story)
    buffer.seek(0)
    
    return send_file(buffer, as_attachment=True, download_name=f"Simulacao_{nome_cliente}.pdf", mimetype='application/pdf')