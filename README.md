# Erro Fácil

Cole um erro de Python e receba a explicação e a solução em português simples. Funciona sem internet, sem cadastro e sem IA.

**Use agora:** https://nuzi-ai-tools.github.io/erro-facil/

## Como usar

Baixe o projeto e abra o arquivo `index.html` no navegador. Não precisa instalar nada.

## Como adicionar um erro

1. Copie um arquivo da pasta `erros/` e mude o nome dele.
2. Preencha os campos abaixo.
3. Rode `python testar.py`. Ele provoca o erro de verdade e confere se a solução funciona.
4. Rode `python construir.py` para colocar o erro novo na página.
5. Envie um pull request.

| Campo | O que é |
|---|---|
| `id` | O nome do arquivo, sem `.json` |
| `titulo` | O problema em poucas palavras |
| `categoria` | Uma destas: Sintaxe, Variáveis e nomes, Tipos de dados, Listas e dicionários, Funções, Bibliotecas e módulos, Arquivos e caminhos ou Outros |
| `mensagem` | A última linha que o Python mostra ao rodar `exemplo_errado` |
| `padrao` | Expressão regular que reconhece a mensagem |
| `explicacao` | O que aconteceu. `{1}` é trocado pelo primeiro trecho entre parênteses do `padrao` |
| `passos` | O que fazer, em ordem |
| `exemplo_errado` | Programa curto que causa o erro |
| `exemplo_certo` | O mesmo programa corrigido |

Escreva para quem começou a programar ontem: frases curtas e sem termos técnicos.

## Limites

As mensagens mudam um pouco entre versões do Python. O projeto foi feito para o Python 3.10 ou mais novo.

## Licença

MIT. Veja o arquivo `LICENSE`.
