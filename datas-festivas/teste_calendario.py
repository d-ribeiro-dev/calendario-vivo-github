from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from atualizar_calendario import atualizar_readme, INICIO, FIM

with TemporaryDirectory() as pasta:
    arquivo = Path(pasta) / "README.md"

    arquivo.write_text(INICIO + "\nBanner antigo\n" + FIM, encoding="utf-8")

    atualizar_readme(arquivo, date(2026, 12, 11))

    assert arquivo.read_text(encoding="utf-8") == INICIO + FIM

    print("PASS: Banner removido corretamente")
