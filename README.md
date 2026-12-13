# ATLAS CORE — Site institucional

Site estático responsivo feito em HTML, CSS e JavaScript puro. Não exige Node.js, banco de dados, chaves de API ou build.

## Visualizar localmente

Abra `index.html` em um navegador. Para desenvolvimento, também pode usar a extensão Live Server do VS Code.

## Publicar gratuitamente no Cloudflare Pages

1. Crie um repositório público ou privado no GitHub e envie `index.html` e `README.md` para a raiz.
2. Entre em https://dash.cloudflare.com/ e crie uma conta gratuita.
3. Abra **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
4. Escolha o repositório do ATLAS CORE.
5. Em configuração de build, deixe o comando de build vazio e defina o diretório de saída como `/` (raiz do repositório).
6. Clique em **Save and Deploy**. O Cloudflare fornecerá um endereço `*.pages.dev`.

O Cloudflare Pages aceita sites HTML estáticos e pode publicar automaticamente a cada atualização do repositório. Como é um site estático, não há servidor, banco de dados ou segredo de API para configurar. O formulário/terminal de demonstração não envia dados: ele apenas simula um fluxo no navegador.

## Personalização

O conteúdo, estilos e interações estão concentrados em `index.html` para facilitar a edição inicial. As fontes Manrope e DM Mono são carregadas do Google Fonts; se quiser operação totalmente offline, remova o link do Google Fonts e use fontes locais do sistema.
