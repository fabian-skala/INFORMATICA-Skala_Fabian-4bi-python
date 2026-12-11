from enum import StrEnum


class Sesso(StrEnum):
    MASCHIO = "M"
    FEMMINA = "F"
    ALTRO = "X"
    NON_SPECIFICATO = "N"
    PAROLINO = "P"

    @property
    def descrizione(self) -> str:
        descrizioni = {
            Sesso.MASCHIO: "Maschio",
            Sesso.FEMMINA: "Femmina",
            Sesso.ALTRO: "Altro",
            Sesso.NON_SPECIFICATO: "Preferisco non specificarlo",
            Sesso.PAROLINO: "orecchino"
        }
        return descrizioni[self]

    @classmethod
    def da_input(cls) -> "Sesso":
        while True:
            valore = input("Inserire il sesso (M, F, X, N, P): ").strip().upper()
            try:
                return cls(valore)
            except ValueError:
                opzioni = ", ".join(m.value for m in cls)
                print(f"Valore non valido. Scegli tra: {opzioni}")
    
