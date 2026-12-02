# Contribuindo / Contributing

[Português](#português) · [English](#english)

## Português

Uma contribuição pode ser pequena. Por exemplo, o que o exercício de ordenação deveria mostrar quando os dez números são zero? Um caso assim ajuda quem está aprendendo e protege o comportamento nas próximas mudanças.

### Abra uma issue

Consulte as [issues existentes](https://github.com/LuizBraga321/atividades-algoritmos-c/issues). Para relatar um erro, informe o caminho do exercício, o compilador e a versão, o comando usado, a entrada, a saída observada e a esperada. Para sugerir um exercício, diga o conceito e o nível. Você pode enviar um ajuste pequeno diretamente por pull request.

### Prepare e teste a mudança

1. Faça um fork, clone o seu fork e crie uma branch descritiva, por exemplo `git switch -c teste/ordenacao-zeros`.
2. Mantenha os caminhos publicados. Para uma nova atividade independente, siga `Aula_NN_NN_tema.c` e escreva um `main(void)`. Use C17 nas atividades e C99 no Visão do Banco. Se acrescentar um módulo ao simulador, atualize a lista de fontes em `tests/build_programs.py` e o projeto do Code::Blocks.
3. Use quatro espaços de recuo, nomes que expliquem o papel de cada variável e funções com uma responsabilidade clara. Verifique a leitura antes de usar os dados e feche arquivos e libere memória nos caminhos de saída. Siga o estilo do arquivo editado.
4. Em `tests/run_tests.py`, exercite o programa com sua entrada real. Verifique a saída ou o arquivo gerado. Inclua um caso normal e, quando fizer sentido, um valor de limite ou uma entrada inválida. Para sorteios, confira propriedades que valem para qualquer resultado.
5. Na raiz do projeto, execute `python3 tests/run_tests.py`. Para usar Clang no Linux ou macOS, execute `CC=clang python3 tests/run_tests.py`. No Windows com o inicializador do Python, use `py -3 tests/run_tests.py`. A suíte requer Python 3.8+ e GCC ou Clang no `PATH`.
6. Inclua novos exercícios na [trilha](docs/learning-path.md). Atualize as duas versões do README quando mudarem os comandos, o conteúdo ou o comportamento documentado.

### Envie um pull request

Faça commits que descrevam cada alteração. Envie a branch ao seu fork e abra um [pull request para `main`](https://github.com/LuizBraga321/atividades-algoritmos-c/compare). Explique o que mudou, por quê e como você testou. Para mudanças de comportamento, inclua um exemplo antes/depois. Vincule a issue, se houver, e confira os resultados de GCC e Clang na aba **Checks**.

Envie código ou documentação que você tenha o direito de distribuir sob a [MIT](LICENSE). Identifique a origem e preserve os avisos de qualquer material de terceiros autorizado. Para explicar uma atividade de aula, prefira exemplos e descrições de sua autoria.

## English

A small contribution is welcome. For example, what should the sorting exercise print when all ten inputs are zero? A case like this helps learners and gives future contributors a way to check their changes.

### Open an issue

Search [existing issues](https://github.com/LuizBraga321/atividades-algoritmos-c/issues). For a bug, give the exercise path, compiler and version, command, input, actual output and expected output. For a new exercise, describe the concept and suggested level. Small fixes can go directly to a pull request.

### Prepare and test your change

1. Fork the project, clone your fork and create a descriptive branch, for example `git switch -c test/sort-all-zeros`.
2. Preserve published paths. For a new standalone exercise, follow `Aula_NN_NN_tema.c` and provide a `main(void)`. Use C17 for exercises and C99 for Visão do Banco. If you add a module to the simulator, update the source list in `tests/build_programs.py` and the Code::Blocks project.
3. Indent with four spaces, choose names that explain each variable's role and give functions a clear responsibility. Check input before using it, and close files and free memory on exit paths. Follow the surrounding file's style.
4. Exercise the actual program in `tests/run_tests.py`. Check its output or generated file. Include a normal case and, where applicable, a boundary or invalid input. For random draws, check properties that hold for every possible outcome.
5. From the repository root, run `python3 tests/run_tests.py`. On Linux or macOS, use `CC=clang python3 tests/run_tests.py` to select Clang. With the Windows Python launcher, use `py -3 tests/run_tests.py`. The suite requires Python 3.8+ and GCC or Clang on your `PATH`.
6. Add new exercises to the [learning path](docs/learning-path.md). Update both READMEs when the commands, content or documented behavior change.

### Submit a pull request

Make commits that describe each change. Push the branch to your fork and open a [pull request against `main`](https://github.com/LuizBraga321/atividades-algoritmos-c/compare). Explain what changed, why and how you tested it. For a behavior change, include a before-and-after example. Link the issue if one exists and review the GCC and Clang results in the **Checks** tab.

Submit code or documentation you have the right to distribute under the [MIT license](LICENSE). Identify the source and preserve notices for authorized third-party material. Use your own examples and wording when explaining a classroom exercise.
