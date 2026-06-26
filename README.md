# 🏥 IntercorrênciaRH — Solar Cuidados
### Sistema de Gestão Operacional v2.0

---

## 📋 Sobre o Sistema

Sistema completo de gestão da equipe de Intercorrência da Solar Cuidados, desenvolvido com **Streamlit + Python + SQLite**.

### ✅ Funcionalidades

| Módulo | Descrição |
|--------|-----------|
| 🏠 Dashboard | Central de comando com KPIs em tempo real |
| 👥 Equipe | Gestão completa com cards e perfis 360° |
| 🕐 Ponto | Controle de faltas, atestados e atrasos |
| 📅 Escalas | Visualização da escala 12x36 mensal |
| 🔄 Trocas | Registro e histórico de trocas de plantão |
| 🛡️ Coberturas | Gestão de coberturas com banco de horas automático |
| ⏱️ Banco de Horas | Saldo, entradas, saídas e compensações |
| 🏖️ Férias | Agendamento e calendário de férias |
| 📊 Indicadores | Dashboard executivo estilo Power BI |
| 📋 Relatórios | Exportação em CSV e Excel |
| 💬 WhatsApp IA | Importação de mensagens com Inteligência Artificial |
| 🤖 Assistente IA | Chat contextual sobre a equipe |
| ⚙️ Configurações | Usuários, backup e importação de dados |

---

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.10+
- pip

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/IntercorrenciaRH.git
cd IntercorrenciaRH
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Execute o sistema
```bash
streamlit run app.py
```

O sistema abrirá automaticamente no navegador em `http://localhost:8501`

---

## 🔐 Credenciais de Acesso

| Usuário | Senha | Perfil |
|---------|-------|--------|
| `admin` | `admin123` | Administrador |
| `supervisor` | `sup123` | Supervisor |

> ⚠️ **Altere as senhas padrão antes de usar em produção!**

---

## 🤖 Configuração da IA (opcional)

Para usar o Assistente IA e o Leitor de WhatsApp com IA real:

1. Obtenha uma chave de API Anthropic em [console.anthropic.com](https://console.anthropic.com)
2. Configure a variável de ambiente:
```bash
export ANTHROPIC_API_KEY=sua_chave_aqui
```

> Sem a chave, o sistema funciona com parsing por regras (modo offline).

---

## 🎨 Identidade Visual

Paleta Solar Cuidados:
- **Roxo Principal:** `#64003C`
- **Roxo Escuro:** `#3D0025`
- **Dourado:** `#E69600`
- **Verde:** `#16A34A`
- **Vermelho:** `#DC2626`

---

## 📁 Estrutura do Projeto

```
IntercorrenciaRH/
├── app.py                  # Aplicação principal
├── requirements.txt        # Dependências
├── README.md
├── database/
│   ├── db.py               # Banco de dados SQLite
│   ├── seed.py             # Dados iniciais
│   └── intercorrencia.db   # Banco de dados (auto-gerado)
├── assets/
│   └── colors.py           # Paleta de cores e CSS
├── services/
│   └── ai_parser.py        # Serviço de IA (WhatsApp + Chat)
├── utils/
│   └── helpers.py          # Utilitários e queries
├── exports/                # Relatórios exportados
└── backups/                # Backups do banco
```

---

## 📊 Dados Pré-carregados

O sistema vem com **25 colaboradores** da Intercorrência já cadastrados conforme planilha oficial de junho/2026, incluindo:
- Técnicos de Enfermagem
- Enfermeiros de Rota
- Enfermeiros da Intercorrência
- Status atualizado (Ativo, Férias, Afastado, Licença)

---

## 🔄 Atualizações Futuras

O sistema foi arquitetado para expansão modular. Próximas versões podem incluir:
- Módulo de Qualidade
- Ouvidoria
- Escalas Automáticas com IA
- Integração WhatsApp API (Twilio/Z-API)
- Aplicativo Mobile

---

*IntercorrênciaRH v2.0 — Solar Cuidados © 2026*
