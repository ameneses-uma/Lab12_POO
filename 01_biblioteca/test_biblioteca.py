from biblioteca import Libro, Biblioteca

def test_busqueda():
    b = Biblioteca(); b.agregar_libro(Libro('Python', 'Ana', 2022))
    assert b.buscar_por_titulo('Python').autor == 'Ana'
    assert b.buscar_por_titulo('Otro') is None

def test_prestamo_repetido():
    b = Biblioteca(); b.agregar_libro(Libro('Python', 'Ana', 2022))
    assert b.prestar_por_titulo('Python') is True
    assert b.prestar_por_titulo('Python') is False
    assert b.prestar_por_titulo('Otro') is False

def test_listar_disponibles():
    b = Biblioteca(); a = Libro('A','B',2020); c = Libro('C','D',2021)
    b.agregar_libro(a); b.agregar_libro(c)
    b.prestar_por_titulo('A')
    assert b.listar_disponibles() == [c]
