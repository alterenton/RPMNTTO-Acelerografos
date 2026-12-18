import subprocess

datos = {
    "terreno": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-071__HospitalSullana\EdificioHospitalSullana\Terreno\Datos",
    "aisladores": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-071__HospitalSullana\EdificioHospitalSullana\Aisladores\Datos",
    "azotea": r"C:\Users\Hyerson\Documents\Informes_Mantenimientos\RPMNTTO-2026-071__HospitalSullana\EdificioHospitalSullana\Azotea\Datos"
}

canales = {
    "*.HNZ",
    "*.HNN",
    "*.HNE"
}

argumentos = ["obspy-scan"]

for canal in canales:
    argumentos.extend(["--id", canal])

argumentos.append(str(datos["azotea"]))

subprocess.run(argumentos, check=True)