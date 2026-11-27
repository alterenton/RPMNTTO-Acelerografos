import subprocess
from pathlib import Path
import obspy
from datetime import datetime, timedelta

estaciones = {
    "sotano": {
        "datos": Path(r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-054__SanFelipe890\DataSotano\Data\DATALOG"),
        "calibracion": {
            "tipo": "con_tres",
            "archivos": {
                "z": Path(r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-065__LosPinos\Sotano\Calibracion\2026-11-09-1849-32S.SI62N_001_HNZ___.SAC"),
                "n": Path(r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-065__LosPinos\Sotano\Calibracion\2026-11-09-1849-32S.SI62N_001_HNN___.SAC"),
                "e": Path(r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-065__LosPinos\Sotano\Calibracion\2026-11-09-1849-32S.SI62N_001_HNE___.SAC"),
            },
        },
    },
    "azotea": {
        "datos": Path(r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-054__SanFelipe890\DataAzotea\Data\DATALOG"),
        "calibracion": {
            "tipo": "solo_uno",
            "archivo": Path(r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-041__Arequipa4405\DataSotanoArequipa4405\2026-08-17-2040-44S.MF33N_003.MSEED"),
        },
    },
}

def cargar_calibracion(nombre_estacion):
    config = estaciones[nombre_estacion]["calibracion"]

    if config["tipo"] == "solo_uno":
        stream = obspy.read(str(config["archivo"]))
        orden = {"z":0, "n":1, "e":2}
        stream.traces.sort(key=lambda tr:orden.get(tr.stats.channel[-1].lower(), 99))
        return stream

    if config["tipo"] == "con_tres":
        stream = obspy.Stream()
        for eje in ("z", "n", "e"):
            stream += obspy.read(str(config["archivos"][eje]))
        return stream

    raise ValueError(f"Tipo de calibración desconocido: {config['tipo']}")

# las fechas luego de la observacion son colocados manualmente
fechas = {
    "inicio": {
        "dia": 23,
        "mes": "Apr",
        "anio": 2026
    },
    "final": {
        "dia": 2,
        "mes": "Oct",
        "anio": 2026
    }
}
canales = (
    "*__.HNZ",
    "*__.HNN",
    "*__.HNE"
)
def formato_tiempo(una_fecha, dia_siguiente=False):
    meses = {
        "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4,
        "May": 5, "Jun": 6, "Jul": 7, "Aug": 8,
        "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
    }

    resultado = datetime(
        una_fecha["anio"],
        meses[una_fecha["mes"]],
        una_fecha["dia"],
    )

    if dia_siguiente:
        resultado += timedelta(days=1)

    return resultado.strftime("%Y-%m-%dT%H:%M:%S")

def generar_disponibilidad(nombre_estacion, modo=0, guardar=False):
    argumentos = ["obspy-scan"]
    if modo != 0:
        argumentos.extend([
            "--verbose",
            "--start-time", formato_tiempo(fechas["inicio"]),
            "--end-time", formato_tiempo(fechas["final"], dia_siguiente=True),
        ])
        for canal in canales:
            argumentos.extend(["--id", canal])

    if guardar:
        argumentos.extend(["--output", str(f"disponibilidad_{nombre_estacion}.png")])
        
    argumentos.append(str(estaciones[nombre_estacion]["datos"]))
    subprocess.run(argumentos, check=True)
    
if __name__ == "__main__":
    generar_disponibilidad("azotea", modo=0, guardar=False)
