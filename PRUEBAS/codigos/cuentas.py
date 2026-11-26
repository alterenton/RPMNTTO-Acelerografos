import obspy
import numpy as np
import matplotlib.pyplot as plt

archivos_calibracion = {
    "solo_uno": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-061__Felizia\DataSotanoFelizia\Calibracion\2026-10-19-1649-04S.CH05N_003.MSEED",
    "con_tres": {
        "z": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-065__LosPinos\Sotano\Calibracion\2026-11-09-1849-32S.SI62N_001_HNZ___.SAC",
        "n": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-065__LosPinos\Sotano\Calibracion\2026-11-09-1849-32S.SI62N_001_HNN___.SAC",
        "e": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-065__LosPinos\Sotano\Calibracion\2026-11-09-1849-32S.SI62N_001_HNE___.SAC"
    }
}

# Modo 0 significa con un archivo de calibracion
# Modo 1 significa con tres archivos de calibracion
modo = 1

if modo==0:
    st = obspy.read(archivos_calibracion["solo_uno"])
    orden = {
            "Z": 0,
            "N": 1,
            "E": 2
        }
    st.traces.sort(key=lambda tr: orden.get(tr.stats.channel[-1], 99))
else:
    st = obspy.Stream()
    for clave, ruta in archivos_calibracion["con_tres"].items():
        st += obspy.read(ruta)

fig, axes = plt.subplots(
        len(st),
        1,
        figsize=(12,7),
        sharex=True
    )

resultados = {}

for ax, tr in zip(axes, st):
    data = tr.data.astype(float)
    maximo = np.max(data)
    minimo = np.min(data)

    tiempo = tr.times("matplotlib")
    manager = plt.get_current_fig_manager()
    
    ax.plot(
        tiempo,
        data,
        linewidth=1.2,
        label=f"{tr.id}"
    )
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Amplitud [cuentas]")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    plt.tight_layout()
    plt.show(block=False)

    puntos = plt.ginput(2, timeout=-1)
    punto_a, punto_b = puntos
    if punto_a[1] > punto_b[1]:
        punto_max = punto_a
        punto_min = punto_b
    else:
        punto_max = punto_b
        punto_min = punto_a

    tiempo_max, valor_max = punto_max
    tiempo_min, valor_min = punto_min

    ax.scatter(
        [tiempo_max],
        [valor_max],
        s=60,
        marker="o",
        zorder=5,
        label=(
            f"Máximo manual: {valor_max:.2f} cts\n"
            f"Máximo automático: {maximo:.2f} cts"
        )
    )
    ax.scatter(
        [tiempo_min],
        [valor_min],
        s=60,
        marker="o",
        zorder=5,
        label=(
            f"Mínimo manual: {valor_min:.2f} cts\n"
            f"Mínimo automático: {minimo:.2f} cts"
        )
    )
    ax.legend()
    plt.draw()

def aguardar(n):
    if(n==0):
        plt.tight_layout()
        plt.show()
    else:
        fig.savefig("cuentas.png", bbox_inches="tight")

aguardar(0)