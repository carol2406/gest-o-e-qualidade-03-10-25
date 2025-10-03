import pytest
from biblioteca import Livro, Biblioteca


# 1. Teste unitário: validar emprestar_livro isolado
def test_emprestar_livro_unitario():
    livro = Livro("Python Básico", "Autor X")
    biblioteca = Biblioteca()
    biblioteca.adicionar_livro(livro)

    resultado = biblioteca.emprestar_livro("Python Básico")
    assert resultado is True
    assert livro.disponivel is False


# 2. Teste de integração: adicionar e emprestar
def test_integracao_adicionar_emprestar():
    biblioteca = Biblioteca()
    livro1 = Livro("Livro A", "Autor A")
    livro2 = Livro("Livro B", "Autor B")

    biblioteca.adicionar_livro(livro1)
    biblioteca.adicionar_livro(livro2)

    assert biblioteca.emprestar_livro("Livro A") is True
    assert livro1.disponivel is False
    assert livro2.disponivel is True


# 3. Teste de validação: só empresta se disponível
def test_validacao_emprestimo_so_disponivel():
    biblioteca = Biblioteca()
    livro = Livro("Livro C", "Autor C", disponivel=False)
    biblioteca.adicionar_livro(livro)

    resultado = biblioteca.emprestar_livro("Livro C")
    assert resultado is False
    assert livro.disponivel is False


# 4. Teste de sistema: fluxo completo (adicionar → emprestar → devolver)
def test_fluxo_completo():
    biblioteca = Biblioteca()
    livro = Livro("Livro D", "Autor D")
    biblioteca.adicionar_livro(livro)

    # emprestar
    assert biblioteca.emprestar_livro("Livro D") is True
    assert livro.disponivel is False

    # devolver
    assert biblioteca.devolver_livro("Livro D") is True
    assert livro.disponivel is True