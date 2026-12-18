
local lfs = require("lfs")

local function formato_tamano(bytes)
    if bytes >= 1024^3 then
        return string.format("%.2f GB", bytes / 1024^3)
    else
        return string.format("%.2f MB", bytes / 1024^2)
    end
end

function analizar_folder(ruta)

    local resultado = {
        archivos = 0,
        carpetas = 0,
        tamano = 0,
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

                        local extension =
                            archivo:match("%.([^%.]+)$") or "Sin extension"

                        extension = extension:lower()

                        local tamano = atributos.size or 0

                        resultado.archivos = resultado.archivos + 1
                        resultado.tamano = resultado.tamano + tamano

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

    print("INFORMACION DE CARPETA")
    print("------------------------------")
    print("Archivos:  ", resultado.archivos)
    print("Carpetas:  ", resultado.carpetas)
    print("Tamaño:    ", formato_tamano(resultado.tamano))

    print("\nEXTENSIONES")
    print("------------------------------")

    for extension, datos in pairs(resultado.extensiones) do

        print(string.format(
            "%-20s %5d archivos  %12s",
            extension,
            datos.cantidad,
            formato_tamano(datos.tamano)
        ))

    end

    return resultado
end


-- Ejemplo
analizar_folder("C:/Users/Hyerson/Documents/Informes_Mantenimientos/RPMNTTO-2026-067__Larco791/Sotano/Datos")
