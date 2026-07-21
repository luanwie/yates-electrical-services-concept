# Yates Electrical Services — MVP conceitual

Protótipo conceitual, não oficial, reconstruído do zero a partir da auditoria passiva fornecida em 20–21/07/2026.

## Links públicos

- **Demonstração Vercel:** https://yates-electrical-services-concept.vercel.app/
- **Código no GitHub:** https://github.com/luanwie/yates-electrical-services-concept

O deploy público mantém aviso de protótipo, `robots.txt` bloqueado e header HTTP `X-Robots-Tag: noindex, nofollow`.

## Objetivo

Converter necessidades elétricas locais em duas jornadas claras:

1. **Urgência:** ligação para `(409) 434-9439`.
2. **Serviço planejado:** formulário local de demonstração, sem envio ou armazenamento.

## Stack

HTML semântico, CSS mobile-first e JavaScript mínimo. Não há framework, backend, cookies, analytics, mapa incorporado ou dependência JavaScript externa.

O logo conceitual original está em `assets/yates-logo.svg`. Ele reinterpreta a referência fornecida sem copiar literalmente sua composição.

## Executar

```bash
python -m http.server 4173 --directory .
```

Abra `http://127.0.0.1:4173/` a partir desta pasta.

## Testes

```bash
python -m unittest discover -s tests -v
```

## Limites antes de publicação

- Este projeto contém `noindex` e `robots.txt` com `Disallow: /` por ser protótipo.
- O formulário é demonstrativo: impede o envio e não transmite dados.
- Confirmar licença elétrica, seguro, disponibilidade 24/7, experiência, garantia, endereço completo, área atendida, SLA e escopo comercial.
- Substituir espaços de prova por fotos reais autorizadas; não usar imagens conceituais como trabalhos executados.
- Configurar canal empresarial e política de privacidade revisada antes de ativar formulário.
- Revalidar avaliações e autorização de reprodução; o MVP não fixa nota nem copia depoimentos.
- Fazer revisão jurídica e técnica do conteúdo de segurança.
- O deploy disponível é somente uma demonstração conceitual; não substitui nem altera o site oficial.

## Estrutura

- `index.html`: home
- diretórios de rota: páginas de serviço, institucional, área, contato e privacidade
- `assets/`: CSS, JS e fontes OFL self-hosted
- `tests/`: validação estrutural local
- `screenshots/`: evidências de navegador
- `briefing.md`, `pesquisa.md`, `fontes.md`, `relatorio-de-testes.md`: documentação obrigatória
