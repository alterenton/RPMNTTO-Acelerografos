
local lfs = require("lfs")

function analizar_folder(ruta)

    local resultado = {
        archivos = 0,
        carpetas = 0,
        tamano_total = 0,
        extensiones = {}
    }

    local function recorrer(directorio)

        for archivo in lfs.dir(directorio) do

            if archivo ~= "." and archivo ~= ".." then

                local ruta_completa = directorio .. "/" .. archivo
                local atributos = lfs.symlinkattributes(ruta_completa)

                if atributos then

                    if atributos.mode == "directory" then

                        resultado.carpetas = resultado.carpetas + 1
                        recorrer(ruta_completa)

                    elseif atributos.mode == "file" then

                        local tamano = atributos.size or 0

                        resultado.archivos = resultado.archivos + 1
                        resultado.tamano_total =
                            resultado.tamano_total + tamano

                        local extension =
                            archivo:match("%.([^%.]+)$") or "Sin extension"

                        extension = extension:lower()

                        if not resultado.extensiones[extension] then
                            resultado.extensiones[extension] = {
                                cantidad = 0,
                                tamano = 0
                            }
                        end

                        resultado.extensiones[extension].cantidad =
                            resultado.extensiones[extension].cantidad + 1

                        resultado.extensiones[extension].tamano =
                            resultado.extensiones[extension].tamano + tamano

                    end
                end
            end
        end
    end

    recorrer(ruta)

    return resultado
end


-- Ejemplo de uso
local info = analizar_folder("C:/Users/Hyerson/Documents/Informes_Mantenimientos/RPMNTTO-2026-067__Larco791/Sotano/Datos")

print("Archivos:", info.archivos)
print("Carpetas:", info.carpetas)
print("Tamaño (bytes):", info.tamano_total)
print("Tamaño (MB):", info.tamano_total / (1024 * 1024))

print("\nExtensiones:")

for extension, datos in pairs(info.extensiones) do

    print(
        extension,
        "Cantidad:", datos.cantidad,
        "Tamaño (MB):", datos.tamano / (1024 * 1024)
    )

end
