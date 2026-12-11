# Documentação técnica — GIEducation no n8n

## 1. Objetivo

Demonstrar uma automação de entrada e roteamento de eventos de aprendizagem. O backend envia um evento por HTTP POST; o n8n valida campos essenciais, classifica o resultado e responde com metadados que podem orientar o backend ou uma interface educacional.

## 2. Arquitetura implementada

1. **Webhook - Receber Evento GIEducation:** recebe POST em `gieducation-eventos`, com autenticação `Header Auth` configurada como credencial no n8n.
2. **Code - Sanitizar e Validar Payload:** aceita aliases camelCase/snake_case, limita comprimentos, normaliza identificadores e BNCC, valida status e questão/enunciado e normaliza tentativa.
3. **IF - Payload Valido?:** envia payload válido ao roteamento; caso contrário, segue para HTTP 400.
4. **Respond 400 - Payload Invalido:** retorna JSON de erro.
5. **IF - Precisa Intervencao? (Erro/Parcial):** separa `acerto` dos demais status permitidos.
6. **Code - Montar Diagnostico e Trilha BNCC:** define `REVISAO_GUIADA` para parcial ou `DIAGNOSTICO_E_DICA` para erro, prioridade e `promptPedagogico`; sugere trilha `Reforco_<BNCC>`.
7. **Code - Consolidar Acerto e XP:** define `CONSOLIDAR_XP_E_CONQUISTA`, XP demonstrativo (50 na primeira tentativa, 30 nas demais) e trilha `Avancar_<BNCC>`.
8. **Respond 200 - Retorno Estruturado:** devolve o resultado calculado.

## 3. Contrato de entrada

Campos aceitos:
- `eventId` ou `event_id` (opcional; se ausente, é gerado um identificador local).
- `alunoId` ou `aluno_id` (opcional; padrão `anonimo`).
- `alunoNome` ou `aluno_nome` (opcional).
- `questaoId` ou `questao_id`, ou `enunciado` (ao menos um obrigatório).
- `bncc` (opcional; padrão `GERAL`).
- `status` (obrigatório: `acerto`, `parcial` ou `erro`).
- `tentativa` (opcional; padrão 1).
- `respostaAluno` ou `resposta_aluno` (opcional).

## 4. Exemplos de comportamento

- **Parcial:** gera ação `REVISAO_GUIADA`, prioridade `ALTA` a partir da tentativa 2 e trilha `Reforco_<BNCC>`.
- **Erro:** gera ação `DIAGNOSTICO_E_DICA` e trilha de reforço.
- **Acerto:** gera ação `CONSOLIDAR_XP_E_CONQUISTA`, com XP calculado no fluxo.
- **Inválido:** status não suportado ou ausência de questão/enunciado resulta em HTTP 400.

Os valores de XP são regras demonstrativas deste MVP; valide-os com as regras oficiais do produto antes de uso real.

## 5. Limitações — transparência da implementação

Este JSON implementa ingestão, validação, roteamento e resposta. Ele **não**:
- chama uma API Groq ou um serviço FastAPI;
- gera uma resposta de IA de fato (apenas prepara o prompt);
- grava logs/auditoria em banco de dados;
- persiste ou deduplica `eventId` (logo, não oferece idempotência);
- envia notificações;
- atualiza XP/trilhas em um banco ou no sistema do aluno.

Essas funções exigem nós de integração adicionais, credenciais e contratos reais dos serviços. Não descreva esses recursos como executados até implementá-los e testá-los.

## 6. Segurança e operação

- Credencial Header Auth deve ser criada diretamente no n8n; não exporte nem versiona segredos.
- Use a Production URL após ativar o workflow; a Test URL só funciona durante a escuta de teste.
- Use dados fictícios. Evite nomes, respostas ou identificadores reais de menores em logs e testes.
- O workflow vem inativo. Ative somente após importação, configuração e testes autorizados.
- Sanitização de strings não substitui autorização, rate limiting, validação de negócio ou proteção contra prompt injection.

## 7. Próximas evoluções

1. Adicionar nó HTTP Request para o endpoint real FastAPI/Groq, com timeout e tratamento de falhas.
2. Adicionar persistência de auditoria com política de retenção e acesso.
3. Implementar deduplicação com chave única `eventId` em armazenamento persistente.
4. Adicionar notificação assíncrona e política de retry.
5. Criar testes automatizados para payloads válidos, inválidos, repetidos e indisponibilidade do serviço de IA.
