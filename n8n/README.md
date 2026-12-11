# Atividade n8n — Desafio Richas | GIEducation

**Entrega:** workflow JSON importável + documentação + payloads de teste.  
**Instância informada:** https://gc-n8n.zncnif.easypanel.host  
**Repositório informado:** https://github.com/EduCoderJ/Desafio_Final

## O que este pacote entrega

Workflow MVP com 8 nós que recebe um POST autenticado, normaliza e valida o evento, separa `acerto` de `parcial`/`erro` e devolve uma resposta JSON estruturada.

**Importante — escopo real:** este workflow ainda NÃO chama Groq/FastAPI, não grava auditoria em banco/planilha, não envia notificações e não implementa deduplicação/idempotência persistente. Para não afirmar algo que o JSON não faz, essas integrações estão documentadas como próximas etapas. O nó de diagnóstico apenas monta `promptPedagogico` e metadados para uma futura chamada HTTP. O fluxo está inicialmente inativo.

## Arquivos

- `workflow_gieducation_auditoria_ia.json` — exportação para importar no n8n.
- `DOCUMENTACAO_AUTOMACAO_N8N.md` — documentação técnica e limitações.
- `payload_teste_parcial.json` — exemplo de evento parcial.
- `payload_teste_acerto.json` — exemplo de acerto.
- `payload_teste_invalido.json` — exemplo inválido.

## Importação rápida pelo celular

1. Extraia o ZIP no app Arquivos.
2. Abra `https://gc-n8n.zncnif.easypanel.host` e entre na sua conta.
3. Crie um workflow ou abra o menu `...` e escolha **Import from File**. Selecione o JSON.
4. Abra o nó **Webhook - Receber Evento GIEducation**. Em **Credential for Header Auth**, crie/seleciona uma credencial do tipo Header Auth:
   - **Name:** `x-webhook-token`
   - **Value:** crie um segredo aleatório e privado. Não use o exemplo público nem o coloque no GitHub.
5. Salve. Para testar, abra o nó Webhook e use **Listen for test event** / **Test URL** conforme a interface. Envie um POST com o cabeçalho `x-webhook-token` e um payload de teste.
6. Depois de validar, ative o workflow e use a **Production URL** exibida no próprio nó. Não presuma que a URL de teste é a URL de produção.
7. Faça um teste real controlado antes de entregar. Não afirme que está em produção se não tiver ativado e verificado a execução.

## Teste

Exemplo com `curl` (substitua URL e token localmente; não publique o token):

```bash
curl -X POST 'https://SEU-N8N/webhook/gieducation-eventos' \
  -H 'Content-Type: application/json' \
  -H 'x-webhook-token: SEU_SEGREDO' \
  --data-binary @payload_teste_parcial.json
```

No celular, se não houver terminal, use um cliente HTTP confiável ou o próprio backend de teste. Não cole segredo em sites públicos.

## Publicar no GitHub pelo celular

1. Abra `https://github.com/EduCoderJ/Desafio_Final`.
2. Entre na branch exigida pela atividade e abra/crie a pasta `n8n/`.
3. Toque em **Add file → Upload files** e selecione os arquivos extraídos. Se o site não permitir selecionar vários, envie um por vez.
4. Confirme o commit. Confira se o JSON e o Markdown aparecem na pasta.
5. Copie o link da pasta/arquivo e envie na plataforma da atividade, junto com um print real do workflow no n8n.

## Checklist de entrega

- [ ] JSON importado sem erro.
- [ ] Credencial Header Auth configurada fora do Git.
- [ ] Teste de payload válido executado e resposta 200 conferida.
- [ ] Teste inválido executado e resposta 400 conferida.
- [ ] Workflow ativado somente se estiver pronto e autorizado.
- [ ] Print capturado no n8n real.
- [ ] Arquivos enviados ao repositório e commit conferido.

## Segurança

O JSON não contém credencial. Não compartilhe token, cookies, URL com segredo ou dados pessoais reais de estudantes. Use dados fictícios nos testes. Sanitização de identificadores reduz caracteres inesperados, mas não substitui validação no backend, autorização, proteção contra abuso ou controles de privacidade.
