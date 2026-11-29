<h1 align="center">🏗️ MÓDULO 1 — EVOLUÇÃO DE OBRA</h1>

<h3 align="center">🏢 Simulador Imobiliário Inteligente | Desenvolvimento Web com Python e Flask</h3>

<p align="center">
  Automação de cálculos imobiliários, projeções financeiras e geração de relatórios.
</p>


📌 1. Sobre o projeto
O Módulo 1 — Evolução de Obra é uma aplicação web desenvolvida em Python, utilizando o framework Flask, para simular e organizar uma projeção mensal dos encargos de evolução de obra durante a construção de imóveis adquiridos na planta.

O sistema foi desenvolvido a partir de uma necessidade prática identificada no mercado imobiliário: facilitar a visualização dos valores estimados durante o período de construção, proporcionando maior clareza na apresentação das informações financeiras aos clientes.

A aplicação recebe os parâmetros informados, executa o processamento matemático, organiza os resultados em um cronograma mensal e permite gerar relatórios em PDF.

O projeto integra conhecimentos de Administração, mercado imobiliário, programação, lógica matemática e desenvolvimento de soluções tecnológicas.

🎯 2. Objetivos do desenvolvimento
- Automatizar a distribuição dos percentuais de evolução da obra.
- Organizar informações do cliente e parâmetros do financiamento.
- Processar dados por meio de funções desenvolvidas em Python.
- Gerar projeções mensais de valores estimados.
- Apresentar os resultados em uma interface web.
- Automatizar a geração de relatórios em PDF.
- Aplicar tecnologia para solucionar uma necessidade real do mercado imobiliário.

⚙️ 3. Funcionalidades
👤 Cadastro e informações do cliente
- Registro do nome do cliente.
- Inserção do telefone.
- Seleção de códigos telefônicos nacionais e internacionais, com identificação por bandeiras.
- Registro do endereço de e-mail.

💰 Parâmetros do financiamento
- Valor do financiamento.
- Valor da parcela utilizado como referência.
- Seleção dos sistemas de amortização SAC e PRICE.
- Taxa anual informada.
- Prazo do financiamento em meses.

🏗️ Configuração da evolução da obra
- Definição do prazo restante da construção.
- Configuração do percentual total de evolução.
- Processamento automático dos parâmetros informados.
- Distribuição matemática dos percentuais ao longo dos meses.

📊 Apresentação dos resultados
- Geração automática do cronograma mensal.
- Exibição dos percentuais acumulados de evolução.
- Apresentação dos valores mensais estimados.
- Organização das informações do cliente e do financiamento.
- Formatação monetária no padrão brasileiro.

📄 Relatórios e impressão
- Geração e download de relatórios em PDF.
- Formato A4 horizontal (paisagem).
- Organização das informações financeiras.
- Apresentação do cronograma mensal.
- Inclusão de observações sobre o caráter estimativo dos resultados.
- Impressão diretamente pelo navegador.

🧮 4. Lógica matemática e processamento
O processamento matemático utiliza uma lógica própria para distribuir os percentuais de evolução da obra ao longo do período informado.

A função gerar_taxas_mensais() utiliza combinações de funções trigonométricas de seno e cosseno para calcular os pesos de distribuição.

Os pesos são normalizados e utilizados para distribuir os incrementos percentuais entre os meses da simulação.

O resultado é uma sequência determinística de percentuais acumulados, respeitando o percentual total configurado.
Fórmula utilizada para estimar o valor mensal
Valor estimado = Parcela de referência × Percentual acumulado ÷ 100

O resultado é limitado ao valor da parcela de referência.
Principais funções de processamento
Função	Responsabilidade
parse_numero_brasileiro()	Conversão de números no padrão brasileiro
formatar_brl()	Formatação monetária
formatar_percentual()	Formatação de percentuais
obter_meses_obra()	Definição do período da obra
gerar_taxas_mensais()	Distribuição dos percentuais
montar_cronograma()	Construção do cronograma mensal
normalizar_nome_arquivo()	Padronização do nome do arquivo


Observação técnica: a taxa anual, o sistema de amortização e o prazo do financiamento são parâmetros informativos da simulação. O cálculo da projeção mensal implementado nesta versão utiliza a parcela de referência, o percentual acumulado e o prazo da obra. Não se trata de um motor de amortização bancária.
🛠️ 5. Tecnologias utilizadas
Tecnologia	Aplicação
Python	Linguagem principal e processamento
Flask	Framework de desenvolvimento web
HTML5	Estrutura das páginas e formulários
CSS3	Estilização e identidade visual
JavaScript	Interatividade no navegador
ReportLab	Geração de documentos PDF
Math	Operações matemáticas
Regex	Tratamento e normalização de informações
Pathlib	Manipulação de caminhos e diretórios
Git e GitHub	Controle de versão e publicação


📁 6. Arquitetura e organização do projeto
A aplicação utiliza Flask para gerenciar as rotas, receber os dados dos formulários, executar o processamento e encaminhar os resultados às interfaces HTML.

O processamento principal está concentrado em app.py, enquanto os templates organizam as páginas e os recursos estáticos armazenam os arquivos visuais.
Estrutura de diretórios
Modulo_1/
│
├── app.py
├── core.py
├── pdf_generator.py
├── evolucao_obra.py
├── LICENSE
├── README.md
├── .gitignore
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── resultado.html
│   └── linha_tempo.html
│
└── static/
    ├── style.css
    └── flags/
        ├── br.svg
        ├── us.svg
        ├── pt.svg
        └── ...
Estrutura de referência para a organização do módulo. A publicação deve conter somente os arquivos necessários à versão funcional.
Organização dos principais arquivos
Arquivo	Responsabilidade
app.py	Aplicação principal, rotas e processamento
core.py	Módulo complementar com implementação anterior
pdf_generator.py	Implementação complementar de geração de PDF
evolucao_obra.py	Arquivo de implementação anterior
index.html	Interface de entrada dos dados
resultado.html	Apresentação dos resultados
linha_tempo.html	Interface da linha do tempo
style.css	Estilização da aplicação
flags/	Recursos visuais das bandeiras


🔄 7. Funcionamento da aplicação
O fluxo de utilização está organizado em cinco etapas:

1. Entrada de dados

Preenchimento das informações do cliente e dos parâmetros do financiamento.

2. Configuração da simulação

Definição do prazo restante da obra e do percentual total de evolução.

3. Processamento matemático

Execução das funções responsáveis pela conversão, normalização e distribuição dos percentuais.

4. Construção do cronograma

Organização dos meses, percentuais acumulados e valores estimados.

5. Apresentação e exportação

Exibição dos resultados na interface web e geração do relatório em PDF.

📄 8. Geração de relatórios em PDF
A aplicação utiliza a biblioteca ReportLab para produzir documentos PDF.

O relatório apresenta:
- Identificação do cliente.
- Telefone e e-mail informados.
- Valor do financiamento.
- Parcela utilizada como referência.
- Sistema de amortização.
- Taxa anual.
- Prazo do financiamento.
- Prazo restante da obra.
- Percentual total considerado.
- Cronograma mensal.
- Percentuais acumulados.
- Valores estimados por período.
O documento utiliza formato A4 horizontal (paisagem), com organização visual própria e possibilidade de download.

A aplicação também permite imprimir os resultados diretamente pelo navegador.

🚀 9. Instalação e execução
Pré-requisitos
- Python 3.10 ou superior.
- pip.
- Visual Studio Code ou outro editor de código.
- Navegador atualizado.

1. Clonar o repositório
git clone https://github.com/vanusagomes-dev/modulo_1_evolucao_de_obra.git

2. Acessar a pasta do projeto
cd NOME-DO-REPOSITORIO

3. Criar o ambiente virtual
python -m venv .venv

4. Ativar o ambiente virtual
Windows PowerShell:
.venv\Scripts\Activate.ps1

5. Instalar as dependências
pip install Flask reportlab

6. Executar a aplicação
python app.py

7. Acessar pelo navegador
http://127.0.0.1:5000

🔒 10. Segurança e privacidade dos dados
A aplicação não utiliza banco de dados para persistência das informações dos clientes nesta versão.

Os dados são recebidos pelos formulários e utilizados durante o fluxo de processamento por meio da sessão do Flask.

A sessão padrão do Flask utiliza cookies assinados, portanto não deve ser confundida com armazenamento permanente em banco de dados.

Para a publicação do projeto, devem ser observados os seguintes cuidados:
- Não disponibilizar informações reais de clientes.
- Não publicar relatórios individuais contendo dados pessoais.
- Não expor chaves de segurança ou credenciais.
- Configurar a chave secreta por variável de ambiente.
- Desabilitar o modo de depuração na configuração de produção.
- Manter arquivos temporários e documentos pessoais fora do repositório público.

⚠️ 11. Critérios e limitações da simulação
O Módulo 1 foi desenvolvido para fins de simulação, planejamento e apoio à apresentação comercial.

Os percentuais e valores apresentados são estimativas produzidas pela lógica matemática implementada na aplicação.

A ferramenta não representa:
- Cálculo oficial da CAIXA Econômica Federal.
- Aprovação de financiamento.
- Medição física da evolução da construção.
- Confirmação dos valores efetivamente cobrados pela instituição financeira.
- Definição oficial do fluxo financeiro da construtora.
- Garantia dos valores futuros.
Os valores efetivos dependem das condições contratuais, dos critérios da instituição financeira, das medições e liberações da obra e das demais condições aplicáveis à operação.

A ferramenta tem finalidade exclusivamente auxiliar e não substitui análises contratuais, financeiras ou bancárias.

🏢 12. Aplicação prática no mercado imobiliário
O desenvolvimento surgiu da identificação de uma necessidade real no atendimento de clientes interessados em imóveis adquiridos na planta.

A solução permite transformar parâmetros informados em uma projeção organizada, facilitando a visualização dos possíveis valores durante o período de construção.

O projeto demonstra como conhecimentos de programação e tecnologia podem ser aplicados para estruturar processos comerciais, automatizar cálculos e melhorar a apresentação de informações.

💻 13. Competências técnicas demonstradas
- Programação em Python.
- Desenvolvimento de aplicações web com Flask.
- Construção de interfaces com HTML5 e CSS3.
- Implementação de regras de negócio.
- Lógica matemática aplicada.
- Processamento e normalização de informações.
- Manipulação de dados recebidos por formulários.
- Gerenciamento de sessões.
- Geração automatizada de documentos.
- Criação e formatação de relatórios PDF.
- Organização de projetos e controle de versão.

## 📄 License

Este projeto está licenciado sob a licença MIT.

Copyright (c) 2026 Vanusa Pereira Gomes.

Consulte o arquivo [LICENSE](LICENSE) para mais informações.

👩‍💻 14. Autoria
Desenvolvido por vanusagomes-dev

Projeto desenvolvido a partir da aplicação prática de conhecimentos de Administração, mercado imobiliário, programação, lógica matemática e desenvolvimento web.

GitHub:
https://github.com/vanusagomes-dev

Projeto: Simulador Imobiliário Inteligente
Módulo: 1 — Evolução de Obra

<p align="center">
  Desenvolvimento independente | Tecnologia aplicada ao mercado imobiliário
</p>