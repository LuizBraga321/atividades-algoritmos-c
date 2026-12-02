"""Compile the collection and exercise its public command-line interfaces."""

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from build_programs import build_programs


BANK = "Visao_do_Banco/banco"
SEED = "Aula_09_03a_gerar_clientes_de_teste"
UPDATE = "Aula_09_03_atualizar_saldo"


class Programs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build = tempfile.TemporaryDirectory()
        cls.addClassCleanup(build.cleanup)
        cls.programs = build_programs(Path(build.name))
        cls.exercised = set()
        cls.executions = 0

    @classmethod
    def tearDownClass(cls):
        print(f"{cls.executions} execuções em {len(cls.exercised)} programas.", flush=True)
        missing = cls.programs.keys() - cls.exercised
        # A name or -k on the command line selects only part of the suite.
        if missing and len(sys.argv) == 1:
            raise AssertionError("Programas sem teste: " + ", ".join(sorted(missing)))

    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def run_program(self, name, data="", code=0):
        result = subprocess.run(
            [str(self.programs[name])], input=data, text=True, encoding="utf-8",
            capture_output=True, timeout=5, cwd=self.work,
        )
        type(self).executions += 1
        self.exercised.add(name)
        self.assertEqual(result.returncode, code, f"{name}\n{result.stdout}\n{result.stderr}")
        return result.stdout

    def test_water_threshold_and_mean(self):
        out = self.run_program("Aula_05_01_consumo_agua", "0 20 21 19 40")
        self.assertEqual(out.count("Dentro da média"), 3)
        self.assertEqual(out.count("Acima da média"), 2)
        self.assertTrue(out.endswith("Consumo médio: 20.00 m³\n"))

    def test_coin_menu_recovers_and_counts_cents(self):
        out = self.run_program("Aula_05_02_cofrinho", "9 1 2 3 0")
        self.assertIn("Opção inválida.", out)
        self.assertTrue(out.endswith("Total: R$ 3,50\n"))

    def test_service_ratings_retry_and_alert(self):
        program = "Aula_05_03_atendimento"
        out = self.run_program(program, "-1 11 " + "6 " * 10)
        self.assertIn("Média: 6.00\nAlerta: média abaixo de 7.", out)
        out = self.run_program(program, "7 " * 10)
        self.assertTrue(out.endswith("Média: 7.00\n"))
        self.assertNotIn("Alerta:", out)

    def test_step_goal(self):
        out = self.run_program("Aula_05_04_passos", "0 6000 4000")
        self.assertTrue(out.endswith("Meta atingida em 3 hora(s).\n"))

    def test_count_parity_including_zero(self):
        out = self.run_program("Aula_05_05_pares_impares", "-4 -3 -2 -1 0 1 2 3 4 5")
        self.assertIn("-3 é ímpar.", out)
        self.assertIn("0 é par.", out)
        self.assertTrue(out.endswith("Pares: 5\nÍmpares: 5\n"))

    def test_grade_categories_at_cutoffs(self):
        out = self.run_program("Aula_05_06_notas", "s 7 7 7 S 5 5 5 s 0 0 0 n")
        self.assertTrue(out.endswith("Aprovados: 1\nRecuperação: 1\nReprovados: 1\n"))

    def test_integer_extremes(self):
        out = self.run_program("Aula_05_07_extremos", "-2147483648 0 0 0 0 0 0 0 0 2147483647")
        self.assertEqual(out, "Maior: 2147483647\nMenor: -2147483648\nDiferença: 4294967295\n")

    def test_sign_totals_terminator_and_eof(self):
        program = "Aula_05_08_somas_por_sinal"
        for data in ("5 -2 -3 0 99", "5 -2 -3"):
            with self.subTest(data=data):
                out = self.run_program(program, data)
                self.assertEqual(out, "Positivos: 1, soma 5\nNegativos: 2, soma -5\n")

    def test_repeated_multiplication_table(self):
        out = self.run_program("Aula_05_09_tabuada", "2 s -3 n")
        self.assertIn("2 x 10 = 20\n", out)
        self.assertIn("-3 x 10 = -30\n", out)
        self.assertEqual(out.count(" x "), 20)

    def test_interactive_prime(self):
        out = self.run_program("Aula_05_10_primo", "1 s 2 n")
        self.assertIn("Inteiro positivo: Não é primo.", out)
        self.assertIn("Inteiro positivo: Primo\n", out)

    def test_factorial_bounds_and_retry(self):
        program = "Aula_05_11_fatorial"
        self.assertIn("0! = 1\n", self.run_program(program, "-1 0"))
        self.assertIn("10! = 3628800\n", self.run_program(program, "11 10"))

    def test_guess_game_secret_range_and_attempt_limit(self):
        out = self.run_program("Aula_05_12_adivinhacao", "0 " * 10)
        self.assertEqual(out.count("O número secreto é maior."), 10)
        match = re.search(r"10 tentativas\. O número secreto era (\d+)\.\n$", out)
        self.assertIsNotNone(match)
        self.assertIn(int(match[1]), range(1, 101))

    def test_one_student_full_name(self):
        out = self.run_program("Aula_06_01_um_aluno", "Ana Lima\n8.25\n")
        self.assertEqual(out, "Ana Lima - 8.25\n")

    def test_thirty_students_keep_order(self):
        data = "".join(f"Aluno {i}\n{i % 11}\n" for i in range(1, 31))
        out = self.run_program("Aula_06_02_trinta_alunos", data)
        expected = [f"Aluno {i} - {i % 11:.2f}" for i in range(1, 31)]
        self.assertEqual(out.splitlines()[-30:], expected)

    def test_random_matrix_shape_and_range(self):
        rows = self.run_program("Aula_06_03_matriz").splitlines()
        self.assertEqual(len(rows), 3)
        for row in rows:
            self.assertRegex(row, r"^\d{1,3} - \d{1,3} - \d{1,3}$")

    def test_matrix_keeps_grades_and_means_per_student(self):
        out = self.run_program("Aula_06_04_medias_em_matriz", "0 3 6 7 7 7 10 5 0")
        self.assertEqual(out.splitlines()[-3:], [
            "0.00 | 3.00 | 6.00 | 3.00", "7.00 | 7.00 | 7.00 | 7.00",
            "10.00 | 5.00 | 0.00 | 5.00",
        ])

    def test_search_positions_and_missing_number(self):
        data = "3 4 3 8 9 0 0 7 1 3 "
        program = "Aula_06_05_busca"
        self.assertIn("Posições: 0, 2, 9\n", self.run_program(program, data + "3"))
        self.assertIn("Número não encontrado.", self.run_program(program, data + "10"))

    def test_inventory_thresholds_and_tie(self):
        out = self.run_program("Aula_06_06_estoque", "0 4 5 20 21 21 5 5 5 5")
        self.assertIn("Produto 1: 0 unidade(s) | estoque baixo | esgotado\n", out)
        self.assertIn("Produto 3: 5 unidade(s)\n", out)
        self.assertTrue(out.endswith("Com mais de 20: 2\nMaior estoque: produto 5 (21)\n"))

    def test_greeting(self):
        out = self.run_program("Aula_07_01_saudacao")
        self.assertEqual(out, "Bem-vindo ao mundo das funções em C!\n" * 3)

    def test_double(self):
        for number in (21, -4, 0, 2147483647):
            with self.subTest(number=number):
                out = self.run_program("Aula_07_02_dobro", str(number))
                self.assertEqual(out, f"Dobro: {2 * number}\n")

    def test_larger_of_two(self):
        out = self.run_program("Aula_07_03_maior", "-8 -2")
        self.assertEqual(out, "Maior: -2\n")
        self.assertEqual(self.run_program("Aula_07_03_maior", "5 5"), "Maior: 5\n")

    def test_temperature_fixed_points(self):
        for celsius, expected in ((-40, "-40.00"), (0, "32.00"), (100, "212.00")):
            with self.subTest(celsius=celsius):
                out = self.run_program("Aula_07_04_temperatura", str(celsius))
                self.assertEqual(out, f"{expected} °F\n")

    def test_parity_function(self):
        self.assertEqual(self.run_program("Aula_07_05_par", "0"), "Par\n")
        self.assertEqual(self.run_program("Aula_07_05_par", "-3"), "Ímpar\n")

    def test_calculator(self):
        program = "Aula_07_06_calculadora"
        for op, answer in (("+", "10.00"), ("-", "6.00"), ("*", "16.00"), ("/", "4.00")):
            with self.subTest(op=op):
                self.assertIn(f"Resultado: {answer}\n", self.run_program(program, f"8 {op} 2"))
        self.assertIn("Divisão por zero.", self.run_program(program, "3 / 0", code=1))
        self.assertIn("Operação inválida.", self.run_program(program, "3 ^ 2", code=1))
        self.assertIn("fora do intervalo", self.run_program(program, "1e308 * 1e308", code=1))

    def test_pass_grade(self):
        program = "Aula_07_07_situacao"
        self.assertEqual(self.run_program(program, "6 7 8"), "Média: 7.00\nAprovado\n")
        self.assertEqual(self.run_program(program, "0 0 0"), "Média: 0.00\nReprovado\n")

    def test_prime_square_and_large_prime(self):
        program = "Aula_07_08_primo"
        for number in (-1, 1, 49):
            self.assertEqual(self.run_program(program, str(number)), "Não é primo.\n")
        for number in (2, 17, 2147483647):
            self.assertEqual(self.run_program(program, str(number)), "Primo\n")

    def test_function_multiplication_table(self):
        out = self.run_program("Aula_07_09_tabuada", "-3")
        self.assertEqual(out.splitlines(), [f"-3 x {i} = {-3 * i}" for i in range(1, 11)])

    def test_sales_above_mean(self):
        out = self.run_program("Aula_07_10_vendas", "0 5 5 5 10")
        self.assertEqual(out, "Total: 25.00\nMédia diária: 5.00\nDias acima: 1\n")

    def test_class_statistics(self):
        out = self.run_program("Aula_07_11_turma", "0 1 2 3 4 5 6 7 8 10")
        self.assertEqual(out, "Média: 4.60\nMaior nota: 10.00\nAprovados: 3\n")

    def test_inventory_lookup(self):
        program = "Aula_07_12_estoque"
        data = "0 5 4 10 5 8 7 3 "
        out = self.run_program(program, data + "8")
        self.assertIn("Total: 42\nEstoque baixo: 3 produto(s)\n", out)
        self.assertIn("Índice 7: 3 unidade(s).", out)
        self.assertIn("Produto inexistente.", self.run_program(program, data + "9"))

    def test_product_draw_orders_names_and_counts(self):
        data = "2 1 1 1 4 4 4 4 4 4 4 4\nUva\n3\nAbacate\n4\nBanana\n2\n"
        out = self.run_program("Aula_08_01_sorteio", data)
        self.assertIn("2: 1\n1: 3\n4: 8\n", out)
        self.assertTrue(out.endswith("Abacate | R$ 4.00\nBanana | R$ 2.00\n"
                                     "Uva | R$ 3.00\nNúmeros com frequência par: 4\n"))

    def test_sort_duplicates_and_empty_groups(self):
        program = "Aula_08_02_separar_e_ordenar"
        out = self.run_program(program, "8 -3 0 -2 -9 2 7 6 -1 2")
        self.assertEqual(out, "Positivos pares: 2 2 6 8\nNegativos ímpares: -9 -3 -1\n")
        empty = self.run_program(program, "0 " * 10)
        self.assertEqual(empty, "Positivos pares: nenhum\nNegativos ímpares: nenhum\n")

    def test_animals_first_position_and_no_match(self):
        out = self.run_program("Aula_08_03_animais", "4 2 2 2 4 8 8 9 10 11 12 13 14 15 16\nOnça\n")
        self.assertIn("Nome do animal para a soma 6:", out)
        self.assertIn("Número 4 (posição 1): Onça", out)
        self.assertIn("Número 8 (posição 6): Não existe correspondência.", out)

    def test_fibonacci_ranking_and_tie(self):
        data = "Ana\n2\nBia\n3\nCaio\n4\nDavi\n5\nEva\n4\n"
        out = self.run_program("Aula_08_04_apostadores", data)
        self.assertEqual(out.splitlines()[-3:], ["1º lugar: Caio", "2º lugar: Davi", "3º lugar: Eva"])

    def test_participants_id_collision_and_diagonal(self):
        data = "1\nDora\n2\n3\nBeto\n2\n4\nAna\n2\n5\nCaio\n2\n6\n"
        out = self.run_program("Aula_08_05_participantes", data)
        self.assertTrue(out.endswith("Ana: Sobre a diagonal\nBeto: Abaixo da diagonal\n"
                                     "Caio: Acima da diagonal\nDora: Abaixo da diagonal\n"))

    def test_text_inventory_round_trip(self):
        data = "10\nArroz integral\n4.25\n20\nFeijão\n5\n30\nSal\n0\n"
        out = self.run_program("Aula_09_01_estoque_texto", data)
        self.assertTrue(out.endswith("10 | Arroz integral | R$ 4.25\n20 | Feijão | R$ 5.00\n30 | Sal | R$ 0.00\n"))
        self.assertEqual((self.work / "estoque.txt").read_text(encoding="utf-8"),
                         "10\tArroz integral\t4.25\n20\tFeijão\t5.00\n30\tSal\t0.00\n")

    def test_hr_backup(self):
        out = self.run_program("Aula_09_02_backup_rh", "7\nDocente\n1500\n")
        self.assertIn("Backup salvo em backup_rh.bin.", out)
        self.assertIn(b"Docente\0", (self.work / "backup_rh.bin").read_bytes())

    def test_seed_and_persist_account_balances(self):
        self.assertIn("101 e 202", self.run_program(SEED))
        self.assertIn("Saldo atualizado: R$ 480.00", self.run_program(UPDATE, "101 -20"))
        self.assertIn("Saldo atualizado: R$ 485.25", self.run_program(UPDATE, "101 5.25"))
        self.assertIn("Saldo atualizado: R$ 250.00", self.run_program(UPDATE, "202 0"))
        before = (self.work / "clientes.bin").read_bytes()
        self.assertIn("Conta não encontrada.", self.run_program(UPDATE, "999 10"))
        self.run_program(SEED, code=1)
        self.assertEqual((self.work / "clientes.bin").read_bytes(), before)

    def test_update_requires_data_file(self):
        self.run_program(UPDATE, "101 20", code=1)
        self.assertFalse((self.work / "clientes.bin").exists())

    def test_invalid_movement_keeps_accounts_intact(self):
        self.run_program(SEED)
        database = self.work / "clientes.bin"
        before = database.read_bytes()
        self.run_program(UPDATE, "101 nan", code=1)
        self.assertEqual(database.read_bytes(), before)

    def test_payroll_round_trip(self):
        out = self.run_program("Aula_09_04_folha", "2\n100 0\n101 42")
        self.assertTrue(out.endswith("Registro 100 | 0 hora(s)\nRegistro 101 | 42 hora(s)\n"))
        self.assertGreater((self.work / "folha.dat").stat().st_size, 0)

    def test_ballot_preserves_leading_zeroes_and_twelve_digits(self):
        out = self.run_program("Aula_09_05_urnas", "2\n01 3 9\n012345678901 4 7")
        self.assertTrue(out.endswith("Título 01 | Zona 3 | Voto 9\nTítulo 012345678901 | Zona 4 | Voto 7\n"))
        self.assertIn(b"012345678901", (self.work / "urnas.bin").read_bytes())

    def test_invalid_ballot_never_replaces_previous_data(self):
        file = self.work / "urnas.bin"
        file.write_bytes(b"original")
        for title in ("1234567890123", "1a", "abc"):
            with self.subTest(title=title):
                self.run_program("Aula_09_05_urnas", f"1\n{title} 4 7", code=1)
                self.assertEqual(file.read_bytes(), b"original")

    def test_bank_closed_and_invalid_menu(self):
        out = self.run_program(BANK, "invalido\n4\n2\n3\n0\n")
        self.assertEqual(out.count("Opcao invalida."), 2)
        self.assertEqual(out.count("Abra o banco primeiro."), 2)
        self.assertTrue(out.endswith("Banco encerrado.\n"))

    def test_bank_loan_balance_and_report(self):
        data = ("1\n1\nCliente Teste\n1\n1\n1\n1\n"  # Open checking and savings.
                "1\n3\n100,00\n3\n250\n3\n2\n3\n101\n"  # Deposit, borrow, retry, withdraw.
                "0\n0\n2\n3\n0\n")
        out = self.run_program(BANK, data)
        for message in ("Limite de emprestimo: R$ 250.00", "Emprestimo concedido.",
                        "Cliente nao apto a emprestimo.", "Saldo insuficiente.",
                        "== Saldo Total do banco ==\n1 | R$ 350.00",
                        "Sorteio exige pelo menos cinco clientes.", "Banco encerrado."):
            self.assertIn(message, out)

    def test_bank_last_five_transactions(self):
        deposits = "".join(f"1\n1\n{i}\n" for i in range(1, 7))
        out = self.run_program(BANK, "1\n1\nCliente Teste\n1\n0\n1\n1\n" + deposits + "0\n0\n2\n0\n")
        history = out.split("== Historico de transacoes (ultimos 5 por conta) ==\n")[1]
        self.assertNotIn("Abertura de conta", history)
        entries = re.findall(r"^  Deposito \| \+([\d.]+) \| Saldo R\$ ([\d.]+)$", history, re.MULTILINE)
        self.assertEqual(entries, [("2.00", "3.00"), ("3.00", "6.00"), ("4.00", "10.00"),
                                   ("5.00", "15.00"), ("6.00", "21.00")])

    def test_bank_draw_and_prize_report(self):
        signup = "".join(f"Pessoa {i}\n2\n0\n" for i in range(1, 6))
        fund = "".join(f"1\n{i}\n1\n2\n1000\n4\n0\n" for i in range(1, 6))
        out = self.run_program(BANK, "1\n5\n" + signup + "0\n3\n1\n" + fund + "0\n3\n2\n0\n")
        self.assertIn("Sorteio cancelado: todos os cinco devem possuir titulo.", out)
        win = re.search(r"Vencedor: Pessoa ([1-5]) \| (\d{4})-02 \| "
                        r"Premio: R\$ 10000\.00 \| Novo saldo: R\$ 11000\.00", out)
        self.assertIsNotNone(win)
        self.assertEqual(int(win[2]), 999 + int(win[1]))
        self.assertIn("== Saldo Total do banco ==\n5 | R$ 15000.00", out)
        self.assertIn(f"== Clientes Contemplados no Sorteio ==\nPessoa {win[1]} | {win[2]}-02 | R$ 10000.00", out)

    def test_rejected_input(self):
        cases = [
            ("Aula_05_01_consumo_agua", "-1"), ("Aula_05_01_consumo_agua", "nan 1 1 1 1"),
            ("Aula_05_04_passos", "-1"), ("Aula_05_08_somas_por_sinal", "2 texto"),
            ("Aula_05_10_primo", "0"), ("Aula_05_11_fatorial", "abc"),
            ("Aula_06_01_um_aluno", "Nome sem nota\n"), ("Aula_06_06_estoque", "-1"),
            ("Aula_07_02_dobro", ""), ("Aula_07_05_par", "abc"),
            ("Aula_07_06_calculadora", "inf - inf"), ("Aula_07_10_vendas", "inf 1 2 3 4"),
            ("Aula_07_11_turma", "11"), ("Aula_07_12_estoque", "-2"),
            ("Aula_08_01_sorteio", "1 " + "0 " * 11 + "\nProduto\ninf"),
            ("Aula_08_02_separar_e_ordenar", "1 2 3"), ("Aula_08_04_apostadores", "Nome\n41"),
            ("Aula_08_05_participantes", "1\nNome\n171"), ("Aula_08_05_participantes", "0"),
            ("Aula_09_01_estoque_texto", "1\nProduto\ninf\n2\nX\n0\n3\nY\n1"),
            ("Aula_09_02_backup_rh", "1\nDocente\ninf"),
            ("Aula_09_04_folha", "1\n100 -1"), ("Aula_09_05_urnas", "0"),
        ]
        for name, data in cases:
            with self.subTest(program=name, data=data):
                self.run_program(name, data, code=1)
        self.assertEqual(list(self.work.iterdir()), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
