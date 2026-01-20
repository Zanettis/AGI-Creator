# AGI-Creator v2 Evolution - Spec de Implementação

## 1. Visão Geral e Objetivo
Evoluir o AGI-Creator para uma plataforma modular de criação de conteúdo viral. O foco principal é a integração de agentes especializados (Copywriter, Trend Discovery, Content Analyst) em uma interface Streamlit coesa, permitindo a persistência de "Style Blueprints" e um workflow flexível no Studio.

## 2. Análise do Estado Atual (Source of Truth)
- **Arquivos Impactados:**
  - `agents/services.py`: Centralização das fábricas de agentes e gerenciamento de instruções.
  - `agents/analysis_agent.py`: Ferramentas de análise local de arquivos JSON e pastas.
  - `app.py`: Navegação principal e layout da sidebar.
  - `pages/1_Trend_Hub.py`, `pages/2_Analysis_Lab.py`, `pages/3_Studio.py`: Implementação das interfaces específicas.
  - `agents/storage.py`: Conexão com Supabase/Postgres.
- **Padrões Identificados:**
  - Uso de `st.session_state` para gerenciar IDs de sessão e histórico de chat por página.
  - Fábrica de agentes desacoplada da UI.
  - Local-first para transcrições (pasta `Videos/`).
- **Dependências/Configs:**
  - `DATABASE_URL` (Supabase)
  - `GROQ_API_KEY`
  - `TAVILY_API_KEY`

## 3. O que NÃO será feito (Scope Guard)
- **Integração com APIs Oficiais de Redes Sociais:** Não haverá postagem automática ou busca via API de IG/TikTok.
- **Download de Vídeos:** O sistema continuará dependendo de transcrições manuais em `Videos/`.
- **Autenticação Multi-usuário:** O sistema permanece monousuário local.

## 4. Plano de Fases (Incremental)

### Fase 1: Persistência de Blueprints (Banco de Dados)
- **Objetivo:** Permitir que análises de sucesso sejam salvas e reutilizadas.
- **Schema Proposto (SQL):**
  ```sql
  CREATE TABLE public.style_blueprints (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      creator_name TEXT NOT NULL,
      blueprint_name TEXT NOT NULL,
      description TEXT,
      blueprint_json JSONB NOT NULL,
      created_at TIMESTAMPTZ DEFAULT now()
  );
  ```
- **Mudanças por Arquivo:**
  - `agents/storage.py`: Adicionar helpers para salvar e listar blueprints.
  - `pages/2_Analysis_Lab.py`: Adicionar botão "Salvar Blueprint" após a análise.
- **Verificação:** Rodar um script de teste que insere um blueprint e recupera via SQL.

### Fase 2: Studio Flexível e Progressivo
- **Objetivo:** Implementar o fluxo do `copywriter.md` com controle do usuário.
- **Mudanças por Arquivo:**
  - `pages/3_Studio.py`: Implementar um `st.tabs` para "Pesquisa", "Seleção de Estilo", "Hooks" e "Roteiro Final". O usuário pode pular etapas ou editar os resultados de cada uma antes de prosseguir.
- **Verificação:** Testar o fluxo completo simulando a edição de um relatório de pesquisa gerado pelo agente.

### Fase 3: Implementação do Vault (Gestão de Ativos)
- **Objetivo:** Criar a página de consulta e reuso.
- **Mudanças por Arquivo:**
  - `pages/4_Vault.py` [NEW]: Interface para listar Blueprints e scripts gerados anteriormente (tabelas do Supabase).
  - Incluir botões de "Editar" e "Enviar para Studio" cada Blueprint.
- **Verificação:** Abrir o Vault, selecionar um Blueprint salvo na Fase 1 e verificar se ele carrega corretamente no Studio.

## 5. Estratégia de Testes e Riscos
- **Consistência de Dados:** Garantir que o `blueprint_json` salvo contenha todos os dados técnicos necessários (Hooks, Estrutura, Tom).
- **UX do Studio:** O risco de complexidade no `st.session_state` ao gerenciar fluxos flexíveis. Mitigar usando funções de limpeza de estado bem definidas.
- **Rollback:** Migrações de banco via Supabase Dashboard facilitam o rollback do schema se necessário.
