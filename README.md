# Pensamento computacional e algoritmos em C

[English](README.en.md) · [Trilha por nível](docs/learning-path.md) · [Como contribuir](CONTRIBUTING.md)

[![Compilação e testes](https://github.com/LuizBraga321/atividades-algoritmos-c/actions/workflows/c-ci.yml/badge.svg?branch=main)](https://github.com/LuizBraga321/atividades-algoritmos-c/actions/workflows/c-ci.yml)
[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-blue.svg)](LICENSE)

Aprenda C resolvendo problemas pequenos e conferindo o resultado no terminal. A coleção reúne **41 programas independentes** das aulas 05 a 09 e o **Visão do Banco**, um simulador em que várias funções e arquivos trabalham juntos. A trilha começa com entrada e saída, passa por vetores e ordenação e chega à leitura e escrita de arquivos.

## Primeiro exercício

Você precisa de GCC ou Clang com suporte a C17. O simulador usa C99. Para executar os testes, instale também Python 3.8 ou superior. O código e as mensagens dos programas estão em português.

Em um terminal com Git e GCC, execute os comandos abaixo. Se já baixou o ZIP do GitHub, extraia-o e comece dentro da pasta do repositório.

```sh
git clone https://github.com/LuizBraga321/atividades-algoritmos-c.git
cd atividades-algoritmos-c
mkdir -p build
gcc -std=c17 -Wall -Wextra -Wpedantic Aula_08_02_separar_e_ordenar.c -o build/separar
./build/separar
```

Digite estes dez inteiros e pressione Enter.

```text
8 -3 0 -2 -9 2 7 6 -1 2
```

Saída esperada

```text
Positivos pares: 2 2 6 8
Negativos ímpares: -9 -3 -1
```

O zero fica fora dos dois grupos. Os dois valores iguais a 2 permanecem na saída. Para experimentar, troque os dez valores por zeros e veja como o programa mostra um grupo vazio.

Cada arquivo `Aula_*.c` tem seu próprio `main`. Compile um exercício por vez, substituindo o nome do arquivo no comando. Nos exercícios que usam funções matemáticas como `powl`, acrescente `-lm` após o arquivo-fonte. Para usar Clang, troque `gcc` por `clang`. No PowerShell com MinGW, crie a pasta com `mkdir build`, use `-o build/separar.exe` e execute `.\build\separar.exe`.

## O que estudar

| Onde | O que você pratica |
| --- | --- |
| `Aula_05_*.c` | Contagens, médias, decisões, laços e condições de parada |
| `Aula_06_*.c` | Vetores, matrizes, busca por posição e acompanhamento de estoque |
| `Aula_07_*.c` | Funções para cálculo, validação, tabuada e estatísticas de turma |
| `Aula_08_*.c` | Frequências, ordenação, sequência de Fibonacci e critérios de classificação |
| `Aula_09_*.c` | Registros, arquivos de texto e binários, cópia e atualização de dados |
| [Visão do Banco](Visao_do_Banco/README.md) | Projeto em vários arquivos com contas, empréstimos, histórico e relatórios |
| [tests/](tests/) e [workflow de CI](.github/workflows/c-ci.yml) | Compilação e testes de comportamento em Python e GitHub Actions |

A [trilha de aprendizado](docs/learning-path.md) indica por onde começar e contém um link para cada programa em seu caminho original.

## Dois programas que usam o mesmo arquivo

O gerador da aula 09 cria duas contas fictícias em `clientes.bin`. O atualizador abre o mesmo arquivo e grava o novo saldo da conta escolhida. A partir da raiz, com a pasta `build` criada, rode os dois no mesmo diretório de trabalho.

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic Aula_09_03a_gerar_clientes_de_teste.c -o build/gerar
gcc -std=c17 -Wall -Wextra -Wpedantic Aula_09_03_atualizar_saldo.c -lm -o build/atualizar
(cd build && ./gerar && printf '101 -20\n' | ./atualizar)
```

Na primeira execução, a conta 101 passa de `500.00` para `480.00`. O gerador preserva um `clientes.bin` já existente. Para fazer outra movimentação, execute apenas o atualizador dentro de `build`. Os exercícios de arquivo usam dados locais à pasta de execução. Nos binários, use o mesmo ambiente para criar e ler os registros.

## Visão do Banco

A partir da raiz, compile os dois fontes juntos. Abra o banco com a opção `1` e escolha `0` no menu principal para sair. Os dados desta simulação ficam em memória durante a sessão.

```sh
gcc -std=c99 -Wall -Wextra -Wpedantic Visao_do_Banco/main.c Visao_do_Banco/banco.c -lm -o build/banco
./build/banco
```

No Code::Blocks, abra o [arquivo de projeto](Visao_do_Banco/Visao_do_Banco.cbp) com GCC/MinGW configurado e pressione **F9**. O [guia do simulador](Visao_do_Banco/README.md) explica as regras de contas, empréstimos e sorteios.

## Como verificar suas mudanças

Na raiz, execute o mesmo comando usado pelo GitHub Actions.

```sh
python3 tests/run_tests.py
```

No Windows, também é possível usar `py -3 tests/run_tests.py` com o GCC no `PATH`. A suíte usa a biblioteca padrão do Python, compila com avisos tratados como erros e roda os programas em pastas temporárias. Ela confere a saída, o código de retorno e os arquivos gerados. Entre os casos estão divisão por zero, títulos de eleitor com 12 e 13 dígitos e o histórico das cinco últimas transações do banco.

O GitHub Actions executa a suíte com **GCC e Clang** a cada push em `main` e em pull requests destinados a `main`. [Ver execuções](https://github.com/LuizBraga321/atividades-algoritmos-c/actions/workflows/c-ci.yml)

## Contribuições e licença

Um caso de teste, uma explicação mais clara ou um exercício original são bons pontos de partida. O [guia de contribuição](CONTRIBUTING.md) explica como abrir uma issue, testar e enviar um pull request.

A [licença MIT](LICENSE) abrange o código e a documentação originais deste projeto. Enunciados, slides e outros materiais de terceiros continuam sujeitos aos direitos e às licenças de seus titulares.
