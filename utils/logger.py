
# ============================================================
# IMPORTACIONES
# ============================================================

import logging
import pathlib


# ============================================================
# CONFIGURACIÓN DE DIRECTORIOS
# ============================================================

# Carpeta donde se almacenarán los archivos de log
audit_dir = pathlib.Path("logs")
audit_dir.mkdir(exist_ok=True)


# ============================================================
# CONFIGURACIÓN DEL LOGGING
# ============================================================

logging.basicConfig(
    filename=audit_dir / "suite.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    datefmt="%H:%M:%S",
    encoding="utf-8"
)


# ============================================================
# LOGGER DEL PROYECTO
# ============================================================

# Logger centralizado del proyecto
logger = logging.getLogger("talentolab")
