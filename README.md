# Bem me Quero

Site da loja Bem me Quero: uma vitrine com sacola, e o pedido é enviado pelo WhatsApp (47) 99693-1378.

- `index.html` é a vitrine. O catálogo (fotos, cores e textos) fica em `products.json`. Os preços e o campo "ativo" vêm ao vivo do Supabase (tabela `produtos`). Se o Supabase não responder, a vitrine usa os preços do `products.json`.
- `painel/` é o painel privado, com clientes, pedidos, pagamentos, preços e contas da loja. É preciso entrar com e-mail e senha, e as regras do banco só liberam os dados para a conta da dona.
- `img/` guarda as fotos dos catálogos dos fornecedores.

Hospedagem: o Netlify publica a pasta raiz a cada push na branch `main`.
