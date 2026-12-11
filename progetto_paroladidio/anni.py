from enum import IntEnum


class Anni(IntEnum):
    sixseven = 67
    ninenine = 99
    sixnine = 69
    sixone = 61

    @classmethod
    def da_input(cls) -> "Anni":
        while True:
            valore = input("Inserire età (67, 99, 69, 61): ").strip()
            try:
                return cls(int(valore))
            except ValueError:
                opzioni = ", ".join(str(m.value) for m in cls)
                print(f"Valore non valido. Scegli tra: {opzioni}")