# Mega Portas

Landing page responsiva de portas em ACM sob medida, com atendimento em João Pessoa/PB e cidades circunvizinhas.

## Executar

Requer Node.js 20 ou superior. Não há dependências a instalar.

```sh
npm run dev
```

Acesse http://127.0.0.1:4173. Para usar outra porta, configure a variável de ambiente `PORT`.

## Verificar e gerar os arquivos de publicação

```sh
npm run check
npm run build
```

Publique o conteúdo de `dist/` em qualquer hospedagem estática. O projeto funciona também em um subdiretório, como no GitHub Pages. A publicação automática por GitHub Actions está configurada em `.github/workflows/pages.yml`. No GitHub, selecione **Settings > Pages > Source > GitHub Actions** para habilitar o destino.

## Funcionalidades

- Coleção com filtros por estilo e ampliação das fotos.
- Formulário de orçamento com cidade, medidas opcionais e acabamento.
- Mensagem preparada para WhatsApp: **+55 (83) 98851-1026**. O visitante confirma o envio no próprio WhatsApp.
- Menu mobile, navegação por teclado, foco visível, diálogos nativos e respeito à preferência por movimento reduzido.
- Perguntas frequentes e canal para arquitetos e engenheiros.
- Vídeo de apresentação antes da coleção de estilos, com controles nativos, reprodução inline no celular e capa. O MP4 só é carregado ao iniciar a reprodução e tem metadados no início para facilitar o streaming.

## Conteúdo e manutenção

- `index.html`: textos, telefone visível e links diretos de atendimento.
- `app.js`: número de WhatsApp e interações.
- `styles.css`: identidade visual e regras responsivas.
- `assets/`: fotografias fornecidas pelo proprietário e favicon vetorial.
- `assets/logo-mega-portas.png`: logo com símbolo e texto restaurada a partir da referência fornecida, em PNG preto com fundo transparente. O cabeçalho e o rodapé usam o mesmo arquivo com filtro CSS para exibição em dourado sobre o fundo escuro. Os ícones do navegador e dos atalhos usam o monograma M/porta em dourado, conforme a referência da marca.
- `site.webmanifest`, `favicon.ico` e ícones em `assets/`: identidade para abas, favoritos e atalhos na tela inicial. Os caminhos relativos permitem uso no GitHub Pages. Para regenerar os arquivos PNG/ICO, execute `python scripts/generate-icons.py` com Pillow instalado; essa etapa é opcional, pois os arquivos gerados estão versionados.

Os textos foram adaptados do material fornecido, sem usar os depoimentos fictícios ou promessas absolutas de desempenho. Dimensões, composição, ferragens, disponibilidade, prazo e garantia devem ser confirmados no orçamento. Não há cadastro, armazenamento de dados, ferramentas de rastreamento ou formulários com backend. As fontes DM Sans e Manrope são carregadas do Google Fonts, com alternativas locais se não houver conexão.
