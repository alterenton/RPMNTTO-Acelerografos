local marcas = require("utilidades.requerimientos.marcas")

local function calcular_areg(vout)
    return math.abs(13.5-vout)
end

return {
    sotano = {
        fuente = {
            marca = marcas.mean.nom,
            modelo = marcas.mean.mode,
            capacidad = marcas.mean.capa,
            vin = 223.3,
            vout = 12.9,
            areg = 0.6 -- aca debe de hacerse un calculo osea 13.5 - 12.9 = 0.6, si fuera mas grande que 13.5 usar valor absoluto.
        }
    }
}