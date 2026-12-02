# Computational thinking and algorithms in C

[Português](README.md) · [Learning path](docs/learning-path.md) · [How to contribute](CONTRIBUTING.md#english)

[![Build and tests](https://github.com/LuizBraga321/atividades-algoritmos-c/actions/workflows/c-ci.yml/badge.svg?branch=main)](https://github.com/LuizBraga321/atividades-algoritmos-c/actions/workflows/c-ci.yml)
[![MIT license](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Learn C by solving small problems and checking the results in a terminal. The collection includes **41 standalone programs** from lessons 05–09 and **Visão do Banco**, a banking simulator that brings several functions and source files together. Start with input and output, then work through arrays, sorting and file handling.

## Run your first exercise

You need GCC or Clang with C17 support. The simulator uses C99. To run the tests, also install Python 3.8 or later. The source and program messages are in Portuguese.

In a terminal with Git and GCC, run the commands below. If you downloaded the GitHub ZIP, extract it and start inside the repository directory.

```sh
git clone https://github.com/LuizBraga321/atividades-algoritmos-c.git
cd atividades-algoritmos-c
mkdir -p build
gcc -std=c17 -Wall -Wextra -Wpedantic Aula_08_02_separar_e_ordenar.c -o build/separar
./build/separar
```

Enter these ten integers and press Enter.

```text
8 -3 0 -2 -9 2 7 6 -1 2
```

Expected output

```text
Positivos pares: 2 2 6 8
Negativos ímpares: -9 -3 -1
```

The first line lists positive even numbers and the second lists negative odd numbers. Zero falls outside both groups. Both copies of 2 appear in the output. Try ten zeros to see how the program displays an empty group.

Each `Aula_*.c` file has its own `main`. Compile one exercise at a time by changing the source filename in the command. For exercises that call math functions such as `powl`, add `-lm` after the source file. To use Clang, replace `gcc` with `clang`. In PowerShell with MinGW, create the directory with `mkdir build`, use `-o build/separar.exe` and run `.\build\separar.exe`.

## What you can practice

| Location | What you practice |
| --- | --- |
| `Aula_05_*.c` | Counting, averages, decisions, loops and stopping conditions |
| `Aula_06_*.c` | Arrays, matrices, positional search and stock monitoring |
| `Aula_07_*.c` | Functions for arithmetic, validation, multiplication tables and class statistics |
| `Aula_08_*.c` | Frequencies, sorting, Fibonacci numbers and ranking rules |
| `Aula_09_*.c` | Records, text and binary files, copying and updating data |
| [Visão do Banco](Visao_do_Banco/README.md) | A multi-file project with accounts, loans, transaction history and reports |
| [tests/](tests/) and the [CI workflow](.github/workflows/c-ci.yml) | Builds and behavior tests using Python and GitHub Actions |

The [learning path](docs/learning-path.md) suggests a starting point and links to every program at its original location.

## Two programs that share a file

The lesson 09 generator creates two sample accounts in `clientes.bin`. The updater opens that file and writes the new balance for the selected account. Starting at the repository root with `build` already created, run the two programs in the same working directory.

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic Aula_09_03a_gerar_clientes_de_teste.c -o build/gerar
gcc -std=c17 -Wall -Wextra -Wpedantic Aula_09_03_atualizar_saldo.c -lm -o build/atualizar
(cd build && ./gerar && printf '101 -20\n' | ./atualizar)
```

On the first run, account 101 goes from `500.00` to `480.00`. The generator preserves an existing `clientes.bin`. To enter another transaction, run only the updater from `build`. The file exercises use the process's working directory. For binary records, use the same environment to create and read the data.

## Visão do Banco

From the repository root, compile the two sources together. Open the bank with option `1` and exit with `0` in the main menu. The simulator keeps its data in memory for the current session.

```sh
gcc -std=c99 -Wall -Wextra -Wpedantic Visao_do_Banco/main.c Visao_do_Banco/banco.c -lm -o build/banco
./build/banco
```

In Code::Blocks, open the [project file](Visao_do_Banco/Visao_do_Banco.cbp) with GCC/MinGW configured and press **F9**. The [simulator guide in Portuguese](Visao_do_Banco/README.md) describes account, loan and prize draw rules.

## Check your changes

From the repository root, run the same command as GitHub Actions.

```sh
python3 tests/run_tests.py
```

On Windows, you can also use `py -3 tests/run_tests.py` with GCC on your `PATH`. The suite uses Python's standard library, treats compiler warnings as errors and runs programs in temporary directories. It checks output, exit codes and generated files. Cases include division by zero, 12- and 13-digit voter IDs and the bank's five-transaction history.

GitHub Actions runs the suite with **GCC and Clang** on pushes to `main` and on pull requests targeting `main`. [View workflow runs](https://github.com/LuizBraga321/atividades-algoritmos-c/actions/workflows/c-ci.yml)

## Contributing and license

A test case, a clearer explanation or an original exercise are good first contributions. See the [contribution guide](CONTRIBUTING.md#english) for issues, tests and pull requests.

The [MIT license](LICENSE) covers this project's original code and documentation. Third-party statements, slides and other materials remain subject to their rights holders' terms.
