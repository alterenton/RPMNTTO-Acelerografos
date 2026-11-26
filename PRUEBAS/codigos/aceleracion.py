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

# ------------------------------------------------------------
# FACTORES DE CONVERSIÓN
# ------------------------------------------------------------

# Factor utilizado en tu script anterior:
#
# 0.000476804 / 1000
# = 4.76804e-7 g/cuenta
#
CUENTAS_A_G = 4.76804e-7

# 1 g = 980.665 cm/s²
# 1 Gal = 1 cm/s²
G_A_GAL = 980.665

fig, axes = plt.subplots(
    len(st),
    1,
    figsize=(12, 7),
    sharex=True
)

resultados = {}

for ax, tr in zip(axes, st):
    data = tr.data.astype(float)
    maximo = np.max(data)
    minimo = np.min(data)
    
    amplitud_pp = maximo - minimo
    amplitud_g = amplitud_pp/2 * CUENTAS_A_G
    amplitud_gal = amplitud_g * G_A_GAL

    tiempo = tr.times("matplotlib")
    manager = plt.get_current_fig_manager()
    manager.window.showMaximized()
    ax.plot(
        tiempo,
        data,
        linewidth=1.2,
        label=f"{tr.id}"
    )
    ax.set_xlabel("Tiempo [s]")
    ax.set_ylabel("Aceleración [g]")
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

    diferencia_valor = valor_max - valor_min
    diferencia_g = diferencia_valor/2 * CUENTAS_A_G
    diferencia_gal = diferencia_g * G_A_GAL

    ax.scatter(
        [tiempo_max],
        [valor_max],
        s=60,
        marker="o",
        zorder=5
    )
    ax.scatter(
        [tiempo_min],
        [valor_min],
        s=60,
        marker="o",
        zorder=5
    )
    texto = (
        f"{tr.id}\n"
        f"Manual: {diferencia_gal:.3f} cm/s2 (gal) | {diferencia_g:.3f} g\n"
        f"Automático: {amplitud_gal:.3f} cm/s2 (gal) | {amplitud_g:.3f} g"
    )
    ax.legend([texto], fontsize=9)
    plt.draw()

def aguardar(n):
    if n == 0:
        plt.tight_layout()
        plt.show()
    else:
        fig.savefig("aceleracion.png", bbox_inches="tight")

aguardar(1)