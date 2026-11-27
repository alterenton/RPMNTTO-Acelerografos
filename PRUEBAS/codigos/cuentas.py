import obspy
import numpy as np
import matplotlib.pyplot as plt

from disponibilidad import cargar_calibracion

ejes = {
    "z": "vertical",
    "n": "norte",
    "e": "este"
}
resultados = {}

def obtener_cuentas(nombre_estacion, n):
    st = cargar_calibracion(nombre_estacion)
    fig, axes = plt.subplots(
        len(st),
        1,
        figsize=(12,7),
        sharex=True
    )
    fig.canvas.manager.window.showMaximized()
    # fig.canvas.manager.window.state("zoomed")
    for ax, tr in zip(axes, st):
        data = tr.data.astype(float)
        maximo = np.max(data)
        minimo = np.min(data)

        tiempo = tr.times("matplotlib")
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

        componente = ejes[tr.stats.channel[-1].lower()]
        resultados[componente] = {
            "max": int(round(valor_max)),
            "min": int(round(valor_min))
        }

    if n == 0:
        plt.tight_layout()
        plt.show(block=True)
        plt.close(fig)
    else:
        fig.savefig("cuentas.png", bbox_inches="tight")

    return resultados

if __name__ == "__main__":
    obtener_cuentas("sotano", 0)