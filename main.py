"""Gestor de personal: fichas, especialidades y disponibilidad para ejercicios."""
from dataclasses import dataclass

@dataclass
class Persona:
    nombre: str
    especialidad: str
    disponible: bool = True

class GestorPersonal:
    def __init__(self):
        self.personas = []
    def agregar(self, nombre, especialidad, disponible=True):
        if any(p.nombre.lower() == nombre.lower() for p in self.personas):
            raise ValueError(f"duplicado: {nombre}")
        if not nombre.strip() or not especialidad.strip():
            raise ValueError("nombre y especialidad son obligatorios")
        self.personas.append(Persona(nombre, especialidad, disponible))
    def disponibles(self, especialidad=None):
        return [p for p in self.personas if p.disponible
                and (especialidad is None or p.especialidad == especialidad)]
    def cobertura(self):
        """Por especialidad: (disponibles, total)."""
        r = {}
        for p in self.personas:
            disp, total = r.get(p.especialidad, (0, 0))
            r[p.especialidad] = (disp + (1 if p.disponible else 0), total + 1)
        return r
    def especialidades_sin_cobertura(self):
        return sorted(e for e, (d, _) in self.cobertura().items() if d == 0)

def demo():
    g = GestorPersonal()
    for nombre, esp, disp in [("Ana", "comunicaciones", True), ("Luis", "comunicaciones", False),
                              ("Marta", "sanidad", True), ("Pedro", "logística", False),
                              ("Sofía", "logística", True)]:
        g.agregar(nombre, esp, disp)
    return g

if __name__ == "__main__":
    g = demo()
    for esp, (d, t) in sorted(g.cobertura().items()):
        print(f"{esp}: {d}/{t} disponibles")
    print("Sin cobertura:", g.especialidades_sin_cobertura() or "ninguna")
    print("Comunicaciones disponibles:", [p.nombre for p in g.disponibles("comunicaciones")])
