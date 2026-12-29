from main import GestorPersonal, demo

def test_cobertura():
    g = demo()
    assert g.cobertura()["comunicaciones"] == (1, 2)
    assert g.cobertura()["sanidad"] == (1, 1)

def test_disponibles_por_especialidad():
    g = demo()
    assert [p.nombre for p in g.disponibles("logística")] == ["Sofía"]
    assert len(g.disponibles()) == 3

def test_sin_cobertura():
    g = GestorPersonal(); g.agregar("X", "cocina", False)
    assert g.especialidades_sin_cobertura() == ["cocina"]

def test_duplicado_y_vacio():
    g = demo()
    for args in [("ana", "sanidad"), ("", "sanidad")]:
        try:
            g.agregar(*args); assert False, args
        except ValueError:
            pass

if __name__ == "__main__":
    test_cobertura(); test_disponibles_por_especialidad()
    test_sin_cobertura(); test_duplicado_y_vacio()
    print("4 pruebas OK")
