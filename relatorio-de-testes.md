# Relatório de testes

**Status:** aprovado como protótipo conceitual em 20/07/2026. Não aprovado como site oficial até a validação dos dados empresariais e fluxos operacionais.

## Testes estruturais

Comando executado:

```bash
python -m unittest discover -s tests -v
```

Resultado: **8 testes aprovados, 0 falhas**. A suíte validou 12 rotas, telefone, labels, links internos, metadados, um H1 por página, JSON-LD factual, sitemap, bloqueio de indexação e orçamento de transferência.

## QA em navegador real

O runner `tests/browser_qa.cjs` foi executado em Chrome nas viewports:

- 390 × 844;
- 768 × 1024;
- 1440 × 900;
- 1920 × 1080.

Resultado final após a integração do logo:

- 12 rotas aprovadas;
- zero overflow horizontal;
- zero erros de console ou recursos quebrados;
- zero violações automatizadas pelo axe;
- menu móvel abre e fecha por `Escape`;
- FAQ operável;
- skip link recebe foco;
- formulário apresenta estado local sem fazer requisição;
- screenshots gravadas em `screenshots/`.

## Lighthouse de laboratório

Em três rodadas mobile e três desktop realizadas antes da integração do SVG do logo, as medianas registradas foram:

| Métrica | Mobile | Desktop |
| --- | ---: | ---: |
| Performance | 97 | 100 |
| Acessibilidade | 100 | 100 |
| Boas práticas | 100 | 100 |
| LCP | 1,51 s | 0,37 s |
| CLS | 0 | 0 |
| Transferência | ~109 KB | ~109 KB |

O score SEO permaneceu em 66 porque o protótipo usa deliberadamente `noindex` e `Disallow: /`.

## Verificação do deploy

- GitHub: https://github.com/luanwie/yates-electrical-services-concept
- Vercel: https://yates-electrical-services-concept.vercel.app/
- Status Vercel: `Ready` em produção.
- Home, 11 rotas internas, `robots.txt` e `assets/yates-logo.svg`: HTTP 200.
- Headers confirmados: `X-Robots-Tag: noindex, nofollow`, `X-Content-Type-Options: nosniff` e `Referrer-Policy: strict-origin-when-cross-origin`.
- Console da home pública: zero mensagens e zero erros.

## Segurança operacional e limitações

- Nenhum formulário foi enviado a serviço externo e nenhum link telefônico foi acionado.
- O formulário continua demonstrativo e não transmite nem armazena dados.
- O deploy é uma demonstração não oficial e permanece bloqueado para indexação.
- Licença, seguro, disponibilidade 24/7, experiência, garantia, área atendida, avaliações, imagens reais e destino do formulário ainda exigem validação do proprietário.
