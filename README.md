<div align="center">

<img src="assets/banner.svg" alt="Barbearia Jhow Men: ociosidade, capacidade e retenção de clientes" width="100%">

<br>

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-005FA4?style=flat-square&logo=microsoft&logoColor=white) ![Power Query](https://img.shields.io/badge/Power_Query_M-2C5E7A?style=flat-square&logo=microsoft&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)

<br>

<img src="assets/dashboard_view.png" alt="Visão geral do dashboard" width="100%">

</div>

> Solução de Business Intelligence e Inteligência Comercial desenvolvida para a **Barbearia Jhow Men**. Transforma dados brutos de agendamentos e cadastros em um dashboard executivo para diagnosticar a **ociosidade operacional**, analisar o faturamento por turnos e profissionais e segmentar clientes para ações de **retenção (CRM)**. Os dados vêm do ecossistema do Web App Corte+, passam por uma camada automatizada de anonimização em Python e por higienização e modelagem dimensional no Power BI.

<table>
<tr>
<td width="33%" valign="top">

**💈 Capacidade e ociosidade**

Tempo produtivo real contra o disponível por turno, para achar horários e cadeiras ociosos.

</td>
<td width="33%" valign="top">

**🔁 Retenção de clientes**

Régua de churn e status de CRM a partir dos dias desde o último atendimento, para direcionar ações preventivas.

</td>
<td width="33%" valign="top">

**🔐 Dados mascarados**

Contatos protegidos por hash MD5 em formato inválido para telefonia, nomes sequenciais e `.gitignore` bloqueando bases sensíveis.

</td>
</tr>
</table>

## 📚 Índice

- [🎯 Problema, solução e resultado](#-problema-solução-e-resultado)
- [🏗️ Arquitetura e pilares do painel](#️-arquitetura-e-pilares-do-painel)
- [📁 Estrutura do Repositório](#-estrutura-do-repositório)
- [🐍 Geração de Dados & Engenharia Reversa (Python)](#-geração-de-dados--engenharia-reversa-python)
- [🎯 Desafios do Negócio (User Questions)](#-desafios-do-negócio-user-questions)
- [🔧 Engenharia de Dados & Tratamentos (Power Query)](#-engenharia-de-dados--tratamentos-power-query)
- [📐 Modelagem de Dados (Data Architecture)](#-modelagem-de-dados-data-architecture)
- [📅 Dimensão Temporal Estratégica (`dCalendario`)](#-dimensão-temporal-estratégica-dcalendario)
- [🧠 Colunas Calculadas & Regras de Negócio (CRM Strategy)](#-colunas-calculadas--regras-de-negócio-crm-strategy)
- [📈 Fórmulas DAX Implementadas (Business Rules)](#-fórmulas-dax-implementadas-business-rules)

---

## 🎯 Problema, solução e resultado

<table>
<tr>
<td width="33%" valign="top">

**🧩 O problema**

Horários e cadeiras ociosos, clientes em risco de abandono, relação entre atendimentos concluídos e cancelados e o faturamento contra as metas, tudo sem uma visão única. Os cadastros ainda vinham incompletos (WhatsApp em branco em parte dos registros).

</td>
<td width="33%" valign="top">

**🛠️ A solução**

Anonimização em Python, higienização no Power Query, modelo em esquema estrela e regras em DAX: contato unificado por cliente, régua de churn e cálculo de tempo produtivo real contra o disponível.

</td>
<td width="33%" valign="top">

**📈 O resultado**

Um dashboard executivo com três pilares (financeiro, operacional e retenção) e listas prontas para ações de reengajamento dos clientes em risco.

</td>
</tr>
</table>

---

## 🏗️ Arquitetura e pilares do painel

<p align="center">
  <img src="assets/pipeline-animado.svg" alt="Pipeline da Barbearia Jhow Men: do app Corte+ ao dashboard de CRM" width="100%">
</p>

<table>
<tr>
<td width="33%" valign="top">

**💰 Financeiro e performance**

Faturamento real contra as metas do período, ticket e relação entre atendimentos concluídos e cancelados.

</td>
<td width="33%" valign="top">

**⏱️ Operacional e capacidade**

Tempo produtivo real contra o disponível por turno e profissional, para localizar a ociosidade.

</td>
<td width="33%" valign="top">

**🔁 Estratégico e retenção**

Dias sem aparecer, status de CRM e listas acionáveis para ações preventivas de retenção.

</td>
</tr>
</table>

---

## 📁 Estrutura do Repositório

Para garantir a segurança do portfólio, a árvore de arquivos foi reestruturada. O arquivo `.gitignore` foi configurado para bloquear o upload de bases com dados sensíveis de clientes ou documentações estratégicas internas, mantendo o repositório público 100% seguro:

```text
├── assets/                 # Elementos visuais (Logo Jhow Men e Background do Dashboard)
├── data/                   # Arquivos CSV MASCAREADOS com dados alfanuméricos fictícios
├── script/                 # Script Python de automação, higienização e anonimização
├── src/                    # Arquivo .pbix do Power BI conectado à pasta segura /data
├── .gitignore              # Arquivo de configuração para ocultar dados reais e confidenciais
└── README.md               # Documentação técnica do repositório
```

## 🐍 Geração de Dados & Engenharia Reversa (Python)

Como o projeto original envolve informações comerciais estratégicas e contatos sensíveis de clientes, foi desenvolvido o script de automação `script/dados_ficticios.py` utilizando as bibliotecas Pandas e NumPy:

- **Mascaramento Alfanumérico:** Para evitar o risco de gerar números reais aleatórios por coincidência matemática, o script aplica criptografia MD5 sobre os números originais, mesclando letras e números (`119A1B3C4D`). Esse padrão é estruturalmente inválido na rede de telefonia brasileira, blindando o projeto contra vazamentos e preservando a integridade do tipo de dado Texto.
- **Consistência Estatística:** Os nomes são convertidos para o padrão sequencial (`Cliente 1`, `Cliente 2`) e os telefones fake mantêm a mesma chave estável por cliente. Isso garante que a taxa de recorrência histórica e o comportamento de consumo continuem idênticos aos reais para a perfeita validação do modelo de BI.

## 🎯 Desafios do Negócio (User Questions)

O objetivo principal do painel foi capacitar a gestão com respostas imediatas sobre os gargalos operacionais da barbearia:

- **Gestão de Capacidade:** Quais são os horários e turnos com maior ociosidade de profissionais e cadeiras?
- **Retenção de Clientes:** Qual a quantidade de dias desde o último comparecimento e quais clientes estão em risco crítico de Churn?
- **Performance Operacional:** Qual a relação entre a quantidade de agendamentos concluídos frente aos cancelados?
- **Engenharia Financeira:** Como se comporta o faturamento real frente às metas estipuladas para o período?

## 🔧 Engenharia de Dados & Tratamentos (Power Query)

Após a higienização criptográfica do Python, os dados limpos passam por uma esteira de transformações em linguagem M no Power Query para garantir o padrão corporativo de qualidade (Data Quality).

### 🔹 Tabela: `atendimentos_rows`

- **Redução de Dimensionalidade:** Remoção de chaves internas do sistema e colunas sem valor analítico para as regras de negócio (`id`, `barbearia_id`, `hora_fim`, `forma_pagamento`).
- **Tratamento Numérico:** Limpeza de delimitadores textuais flutuantes (`.`) na coluna `valor_pago` para conversão precisa em formato de moeda (Currency).
- **Padronização Textual:** Uniformização de strings duplicadas ou ambíguas nos nomes dos serviços (`Corte tesoura` e `Corte Na Tesoura` ➡️ `Corte na Tesoura`; `Corte Tradicional` ➡️ `Corte`).
- **Saneamento de Status:** Homologação dos estados dos agendamentos para o padrão capitalizado (`realizado/concluido` ➡️ `Concluído`; `cancelado` ➡️ `Cancelado`; `pendente` ➡️ `Pendente`).
- **Engenharia de Atributos Temporais:**
  - Extração da hora cheia (`Time.Hour`) com base na coluna `hora_inicio` para gerar a coluna `hora_cheia`.
  - Criação da coluna condicional de Turnos (`Manhã`: <= 11h | `Tarde`: <= 17h | `Noite`: <= 23h).
  - Criação de uma coluna de ordenação indexada (`ordem_turno`) para garantir a exibição cronológica correta dos turnos nos visuais do painel.

### 🔹 Tabela: `servicos_rows`

- **Limpeza Cadastral:** Remoção de identificadores do sistema (`id`, `barbearia_id`).
- **Sincronia de Nomenclatura:** Alinhamento estrito dos nomes de serviços com a tabela fato para garantir a integridade referencial (`Corte Na Tesoura` ➡️ `Corte na Tesoura`; `Corte Tradicional` ➡️ `Corte`).
- **Tipagem Correta:** Conversão de preços para Moeda e durações para Inteiro (`Int64.Type`).

## 📐 Modelagem de Dados (Data Architecture)

<p align="center">
  <img src="assets/modelo-estrela.svg" alt="Modelo estrela da Jhow Men: calendário, atendimentos e serviços" width="820">
</p>

O modelo foi desenhado seguindo a arquitetura clássica Star Schema (Esquema Estrela), otimizando a performance de filtragem cruzada e o armazenamento em memória (VertiPaQ).

### Relacionamentos

- `atendimentos_rows` (Tabela Fato) `[data_atendimento]` ➡️ `(N:1)` ➡️ `dCalendario` (Tabela Dimensão) `[Date]`
- `atendimentos_rows` (Tabela Fato) `[servico_nome]` ➡️ `(N:1)` ➡️ `servicos_rows` (Tabela Dimensão) `[nome_servico]`

## 📅 Dimensão Temporal Estratégica (`dCalendario`)

A tabela de tempo foi construída dinamicamente via DAX para capturar o intervalo exato dos dados e enriquecer a análise de sazonalidade com regras específicas para o modelo de negócios de barbearias:

```dax
dCalendario = 
VAR _DataMinima = MIN(atendimentos_rows[data_atendimento])
VAR _DataMaxima = MAX(atendimentos_rows[data_atendimento])
RETURN
ADDCOLUMNS(
    CALENDAR(_DataMinima, _DataMaxima),
    "Ano", YEAR([Date]),
    "Mes_Num", MONTH([Date]),
    "Mes_Nome", UPPER(FORMAT([Date], "mmmm")),
    "Mes_Ano", FORMAT([Date], "mm/yyyy"),
    "Dia", DAY([Date]),
    "Dia_Semana_Num", WEEKDAY([Date], 2), -- 1 = Segunda-feira, 7 = Domingo (Padrão BR)
    
    -- Capitalização padrão do nome do dia da semana (Ex: Segunda-feira)
    "Dia_Semana_Nome", 
        VAR _NomeCompleto = FORMAT([Date], "dddd")
        RETURN UPPER(LEFT(_NomeCompleto, 1)) & LOWER(MID(_NomeCompleto, 2, LEN(_NomeCompleto))),
        
    "Dia_Util", IF(WEEKDAY([Date], 2) IN {6, 7}, "Fim de Semana", "Dia Útil"),
    
    -- Regra de Ouro da Barbearia: Identificação dos dias de faturamento crítico
    "Dias_de_Pico", IF(WEEKDAY([Date], 2) IN {5, 6}, "Dias de Pico", "Dias Regulares")
)
```

## 🧠 Colunas Calculadas & Regras de Negócio (CRM Strategy)

Para suprir a ausência de cadastros perfeitos na origem, foram implementadas inteligências analíticas em DAX na tabela `atendimentos_rows`.

### 1. Unificação de Cadastros de Contato (`contato_unificado`)

Clientes que agendavam por múltiplos canais às vezes ficavam com o WhatsApp em branco em alguns registros. Esta lógica aplica um escopo de cálculo (`ALLEXCEPT`) para varrer o histórico do mesmo cliente e preencher os registros nulos com o maior número alfanumérico encontrado em outros atendimentos:

```dax
contato_unificado = 
VAR _NomeAtual = atendimentos_rows[nome_cliente]
VAR _TelefoneDireto = atendimentos_rows[contato_whatsapp]

-- Busca o maior número de telefone cadastrado para este mesmo cliente no histórico completo
VAR _TelefoneMapeado = 
    CALCULATE(
        MAX(atendimentos_rows[contato_whatsapp]),
        ALLEXCEPT(atendimentos_rows, atendimentos_rows[nome_cliente]),
        atendimentos_rows[contato_whatsapp] <> BLANK() && atendimentos_rows[contato_whatsapp] <> ""
    )
RETURN
IF(ISBLANK(_TelefoneDireto) || _TelefoneDireto = "", _TelefoneMapeado, _TelefoneDireto)
```

### 2. Régua de Churn & Retenção Comercial (`status_cliente_crm`)

Classifica dinamicamente a saúde e a frequência de retorno do cliente com base no tempo de ausência calculada, gerando listas prontas para ações de reengajamento:

```dax
status_cliente_crm = 
VAR Dias = [Dias sem Aparecer]
RETURN
SWITCH(
    TRUE(),
    ISBLANK([Dias sem Aparecer]), "Sem histórico",
    [Dias sem Aparecer] <= 15, "Ativo",
    [Dias sem Aparecer] <= 30, "Em alerta",
    "Crítico"
)
```

## 📈 Fórmulas DAX Implementadas (Business Rules)

As métricas principais foram estruturadas e divididas em três pilares analíticos para responder às dores estratégicas do negócio.

### 1. Pilar Financeiro & Performance

Monitoramento do volume financeiro bruto, ticket médio real por atendimento e acompanhamento de metas estabelecidas.

```dax
// Volume Financeiro Total Bruto Gerado
Faturamento = SUM(atendimentos_rows[valor_pago])

// Ticket Médio Gasto por Agendamento Realizado
Ticket Medio = DIVIDE([Faturamento], [Total Agendamentos], 0)

// Meta de Faturamento Estipulada para o Período Corrente
Meta Junho = 5500
```

### 2. Pilar Operacional & Capacidade Ociosa

Métricas fundamentais para diagnosticar a eficiência de escala da barbearia, calculando horas produtivas reais contra a disponibilidade da jornada física.

```dax
// Volumetria Total de Linhas de Serviços Registradas
Total Agendamentos = COUNTROWS(atendimentos_rows)

// Total de Clientes Únicos Cadastrados na Base do App
Clientes cadastrados = DISTINCTCOUNT(atendimentos_rows[nome_cliente])

// Volumetria de Atendimentos Efetivamente Finalizados com Sucesso
Agendamentos concluídos = 
CALCULATE(
    COUNTROWS(atendimentos_rows),
    atendimentos_rows[status] = "Concluído"
)

// Volumetria de Atendimentos Cancelados no Ecossistema
Agendamentos cancelados = 
CALCULATE(
    COUNTROWS(atendimentos_rows),
    atendimentos_rows[status] = "Cancelado"
)

// Conversão do Tempo de Execução dos Serviços Ativos de Minutos para Horas
Horas Produtivas Totais = 
VAR _MinutosTrabalhados = 
    CALCULATE(
        SUM(servicos_rows[duracao_minutos]),
        atendimentos_rows[status] IN {"concluido", "realizado"}
    )
RETURN
DIVIDE(_MinutosTrabalhados, 60, 0)

// Estimativa de Disponibilidade com Base nos Dias Operacionais Ativos x Jornada Padrão de 8h
Horas Disponiveis Totais = 
VAR _DiasUnicos = 
    CALCULATE(
        DISTINCTCOUNT(atendimentos_rows[data_atendimento]),
        atendimentos_rows[status] <> "concluido" && 
        atendimentos_rows[status] <> "realizado"
    )
RETURN
_DiasUnicos * 8

// Percentual de Ocupação Real das Cadeiras e Profissionais
% Ocupação Real = DIVIDE([Horas Produtivas Totais], [Horas Disponiveis Totais], 0)

// Mapeamento Percentual de Capacidade Ociosa Não Aproveitada
% Ociosidade = 
IF(
    ISBLANK([% Ocupação Real]), 
    1, 
    1 - [% Ocupação Real]
)

// String Dinâmica de Resumo para o KPI de Volume de Caixa
Card 1 Status = 
VAR _Concluidos = [Agendamentos concluídos]
VAR _Cancelados = [Agendamentos cancelados]
RETURN
"Concluídos (" & FORMAT(_Concluidos, "#,##0") & ") | Cancelados (" & FORMAT(_Cancelados, "#,##0") & ")"

// Média de Itens/Serviços Consumidos por Visita Única de Cliente
Média Serviços = 
VAR _TotalServicos = [Total Agendamentos] 
VAR _TotalAtendimentos = [Clientes cadastrados] 
VAR _Media = DIVIDE(_TotalServicos, _TotalAtendimentos, 0)
RETURN
"Média de " & FORMAT(_Media, "0.00") & " serviços por cliente"
```

### 3. Pilar Estratégico & Retenção (Actionable CRM)

Inteligência comercial aplicada para identificar clientes em risco de evasão e criar pontes para ações dinâmicas.

```dax
// Clientes Únicos com Histórico Efetivado e Concluído
Clientes Ativos = 
CALCULATE(
    DISTINCTCOUNT(atendimentos_rows[nome_cliente]),
    atendimentos_rows[status] = "Concluído"
)

// Índice de Frequência de Retorno do Cliente Dentro do Período Mapeado
Taxa de Recorrência = 
VAR _TotalAtendimentos = [Total Agendamentos]
VAR _ClientesAtivos = [Clientes Ativos]
VAR _Taxa = DIVIDE(_TotalAtendimentos, _ClientesAtivos, 0)
RETURN
"Taxa Recorrência: " & FORMAT(_Taxa, "0.00") & "x no período"

// Identificação Cronológica da Última Data de Comparecimento do Cliente
Data Última Visita = 
CALCULATE(
    MAX(atendimentos_rows[data_atendimento]),
    atendimentos_rows[status] = "Concluído"
)

// Régua de Dias de Ausência Corrente (Mapeamento de Gargalo de Churn)
Dias sem Aparecer = 
IF(
    ISBLANK([Data Última Visita]),
    BLANK(),
    DATEDIFF([Data Última Visita], TODAY(), DAY)
)

// Geração de Deep Link Dinâmico para Acionamento de Campanhas de Retenção via WhatsApp
Link WhatsApp = 
VAR Numero_Original = SELECTEDVALUE(atendimentos_rows[contato_unificado])
RETURN
IF(
    Numero_Original = "",
    "Sem cadastro",
    "[https://wa.me/55](https://wa.me/55)" & Numero_Original
)
```