from pathlib import Path
import cv2
import pytesseract
import re

from cuentas import obtener_cuentas
from aceleracion import obtener_aceleracion

arbol_carpetas = Path(__file__).resolve().parents[1]
imagenes_objetivas = {
    "antes": arbol_carpetas / "pantallazos" / "sotano" / "offset1.png",
    "despues": arbol_carpetas / "pantallazos" / "sotano" / "offset2.png"
}

x, y, x2, y2 = 645, 350, 730, 720

def extraer_numero(linea):
    coincidencia = re.search(r"[+-]?\s*\d+(?:[.,]\d+)?", linea)
    if coincidencia is None:
        raise ValueError(f"No se encontró un número en: {linea!r}")

    numero = coincidencia.group().replace(" ", "").replace(",", ".")
    return float(numero) if "." in numero else int(numero)


def extraer_mediciones(ruta, nombre):
    imagen = cv2.imread(str(ruta))
    if imagen is None:
        raise FileNotFoundError(f"No se pudo leer {nombre}: {ruta}")

    recorte = imagen[y:y2, x:x2]
    if recorte.size == 0:
        raise ValueError(f"El recorte está vacío para {nombre}")

    gris = cv2.cvtColor(recorte, cv2.COLOR_BGR2GRAY)
    gris = cv2.resize(gris, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    _, binaria = cv2.threshold(
        gris, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    texto = pytesseract.image_to_string(binaria, lang="eng", config="--psm 6")
    lineas = [linea.strip() for linea in texto.splitlines() if linea.strip()]

    if len(lineas) != 9:
        raise ValueError(
            f"{nombre}: se esperaban 9 valores; se detectaron {len(lineas)}: {lineas}"
        )

    v = [extraer_numero(linea) for linea in lineas]

    return {
        "offset": {
            "chz": {"max": v[0], "min": v[2]},
            "chn": {"max": v[3], "min": v[5]},
            "che": {"max": v[6], "min": v[8]},
        },
        "eficaz": {
            "chz": v[1],
            "chn": v[4],
            "che": v[7],
        },
    }


resultados = {
    nombre: extraer_mediciones(ruta, nombre)
    for nombre, ruta in imagenes_objetivas.items()
}

antes = resultados["antes"]
despues = resultados["despues"]

cuentas_cal = obtener_cuentas("sotano",0)
aceleracion_cal = obtener_aceleracion()

contenido_sensor = f"""return {{
    onda = "Cuadrada",
    sotano = {{
        offset = {{
            ext = "cts",
            antes = {{
                chz = {{ max = {antes['offset']['chz']['max']}, min = {antes['offset']['chz']['min']} }},
                chn = {{ max = {antes['offset']['chn']['max']}, min = {antes['offset']['chn']['min']} }},
                che = {{ max = {antes['offset']['che']['max']}, min = {antes['offset']['che']['min']} }}
            }},
            despues = {{
                chz = {{ max = {despues['offset']['chz']['max']}, min = {despues['offset']['chz']['min']} }},
                chn = {{ max = {despues['offset']['chn']['max']}, min = {despues['offset']['chn']['min']} }},
                che = {{ max = {despues['offset']['che']['max']}, min = {despues['offset']['che']['min']} }}
            }}
        }},
        eficaz = {{
            ext = "cts",
            antes = {{
                chz = {antes['eficaz']['chz']},
                chn = {antes['eficaz']['chn']},
                che = {antes['eficaz']['che']}
            }},
            despues = {{
                chz = {despues['eficaz']['chz']},
                chn = {despues['eficaz']['chn']},
                che = {despues['eficaz']['che']}
            }}
        }},
        calibracion = {{
            vertical = {{
                cuentas = {{
                    max = {cuentas_cal["vertical"]["max"]},
                    min = {cuentas_cal["vertical"]["min"]}
                }},
                aceleracion = {{
                    amp = {aceleracion_cal["vertical"]:.3f}
                }}
            }},
            norte = {{
                cuentas = {{
                    max = {cuentas_cal["norte"]["max"]},
                    min = {cuentas_cal["norte"]["min"]}
                }},
                aceleracion = {{
                    amp = {aceleracion_cal["norte"]:.3f}
                }}
            }},
            este = {{
                cuentas = {{
                    max = {cuentas_cal["este"]["max"]},
                    min = {cuentas_cal["este"]["min"]}
                }},
                aceleracion = {{
                    amp = {aceleracion_cal["este"]:.3f}
                }}
            }}
        }}
    }}
}}
"""

ruta_sensor = arbol_carpetas / "utilidades" / "requerimientos" / "sensor.lua"
ruta_sensor.write_text(contenido_sensor, encoding="utf-8")