local f = {}

local memorias = {
    uno = "eMMC",
    dos = "USB Flash Drive",
    tres = "SD Card",
    cuatro = "microSD"
}

local tecnologias = {
    MEMS = "Sistemas MicroElectroMecánicos (MEMS)",
    FBA = "Acelerómetros de Fuerza Balanceada (FBA)"
}

local marcas = {
    luni = {
        name = "LUNITEK Seismic Recorders Manufacturer",
        web = "https://lunitek.com/"
    },
    sara = {
        name = "SARA Electronic Instruments",
        web = "https://www.sara.pg.it/index.php?lang=en",
        equi = "AceBox"
    },
    nano = {
        name = "NANOMETRICS Listening to the Earth",
        web = "https://nanometrics.ca/home",
        equi = "TitanSMA"
    },
    kine = {
        name = "KINEMETRICS Advancement Through Innovation",
        web = "https://kinemetrics.com/",
        equi = "Etna2"
    },
    mean = {
        name = "MW Mean Well",
        web = "https://www.meanwell.com/",
        mode = "LRS Series",
        capa = "10A@12V"
    },
    morning = {
        name = "Morningstar Corp.",
        web = "https://www.morningstarcorp.com/",
        mode = "SHS-10",
        capa = "10A@12V"
    },
    victron = {
        name = "Victron Energy",
        web = "https://www.victronenergy.com/",
        mode = "Blue Solar PWM - Light",
        capa = "20A@24V"
    },
    ritar = {
        name = "RITAR",
        web = "https://www.ritarpower.com/",
        mode = "RT12120",
        capa = "12V / 12Ah"
    },
    samlex = {
        name = "Samlex",
        web = "https://samlex.com/",
        mode = "SEC-1230UL",
        capa = "12V, 30A"

    }
}

local fecha_mantto = {
    dia = 8,
    mes = 12,
    ano = 2026
}

f.variables = {
    caratula = {
        edificio = "Hospital Apoyo Sullana II-2",
        nro_informe = 71
    },
    fecha = fecha_mantto,
    descripcion = {
        estaciones = "teaiaz",
        terreno = {
            ubicacion = "Terreno",
            marca = marcas.nano.name,
            modelo = marcas.nano.equi,
            tecnologia = tecnologias.FBA,
            serie = 1970
        },
        aisladores = {
            ubicacion = "Aisladores",
            marca = marcas.nano.name,
            modelo = marcas.nano.equi,
            tecnologia = tecnologias.FBA,
            serie = 1971
        },
        azotea = {
            ubicacion = "Azotea",
            marca = marcas.nano.name,
            modelo = marcas.nano.equi,
            tecnologia = tecnologias.FBA,
            serie = 1972
        }
    },
    disponibilidad = {
        enlace = "https://mega.io/es",
        terreno = {
            station = "ED",
            code = "PI04N",
            location = "10",
            inicio = {
                dia = 14,
                mes = 5,
                ano = 2026
            },
            final = fecha_mantto,
            tamano = 8.11,
            ext_tam = "GB",
            archivos = 15008,
            carpetas = 226,
            dispone = 99.9
        },
        aisladores = {
            station = "ED",
            code = "PI04N",
            location = "00",
            inicio = {
                dia = 14,
                mes = 05,
                ano = 2026
            },
            final = fecha_mantto,
            tamano = 11.11,
            ext_tam = "GB",
            archivos = 20002,
            carpetas = 236,
            dispone = 99.9
        },
        azotea = {
            station = "ED",
            code = "PI04N",
            location = "20",
            inicio = {
                dia = 14,
                mes = 05,
                ano = 2026
            },
            final = fecha_mantto,
            tamano = 12.2,
            ext_tam = "GB",
            archivos = 19979,
            carpetas = 232,
            dispone = 100
        }
    },
    suministro = {
        terreno = {
            fuente = {
                marca = "MW Mean Well",
                modelo = "MDR-40-12",
                capacidad = "12V@40W",
                vin = 219.6,
                vout = 13.5,
                areg = 0.0
            },
            controlador = {
                marca = marcas.morning.name,
                modelo = marcas.morning.mode,
                capacidad = marcas.morning.capa,
                vin = 13.49,
                vbat = 13.46,
                vcar = 13.46
            },
            bateria = {
                marca = marcas.ritar.name,
                modelo = marcas.ritar.mode,
                arreglo = "paralelo",
                nro_bat = 2,
                capa_tota = "12V / 24Ah",
                vini = 13.18, -- 10.30
                tdes = 20,
                vfin = 12.92 -- 10:50
            }
        },
        aisladores = {
            fuente = {
                marca = "MW Mean Well",
                modelo = "MDR-40-12",
                capacidad = "12V@40W",
                vin = 220.3,
                vout = 13.52,
                areg = 0.02
            },
            controlador = {
                marca = marcas.morning.name,
                modelo = marcas.morning.mode,
                capacidad = marcas.morning.capa,
                vin = 13.51,
                vbat = 13.50,
                vcar = 13.49
            },
            bateria = {
                marca = marcas.ritar.name,
                modelo = marcas.ritar.mode,
                arreglo = "paralelo",
                nro_bat = 2,
                capa_tota = "12V / 24Ah",
                vini = 13.29, -- 11.51
                tdes = 20,
                vfin = 13.07 -- 12.01
            }
        },
        azotea = {
            fuente = {
                marca = "MW Mean Well",
                modelo = "MDR-40-12",
                capacidad = "12V@40W",
                vin = 220.4,
                vout = 13.55,
                areg = 0.05
            },
            controlador = {
                marca = marcas.morning.name,
                modelo = marcas.morning.mode,
                capacidad = marcas.morning.capa,
                vin = 13.53,
                vbat = 13.50,
                vcar = 13.50
            },
            bateria = {
                marca = marcas.ritar.name,
                modelo = marcas.ritar.mode,
                arreglo = "paralelo",
                nro_bat = 2,
                capa_tota = "12V / 24Ah",
                vini = 13.33, -- 12.50
                tdes = 16,
                vfin = 12.94 -- 13.06
            }
        }
    },
    sensor = {
        onda = "Senoidal",
        terreno = {
            offset = {
                antes = {
                    chz = {
                        max = 11.74,
                        min = 11.59,
                        ext = "mg"
                    },
                    chn = {
                        max = 22.59,
                        min = 22.52,
                        ext = "mg"
                    },
                    che = {
                        max = 5.341,
                        min = 5.277,
                        ext = "mg"
                    }
                },
                despues = {
                    chz = {
                        max = 169.5,
                        min = -42.66,
                        ext = "ug"
                    },
                    chn = {
                        max = 36.50,
                        min = -34.50,
                        ext = "ug"
                    },
                    che = {
                        max = 29.00,
                        min = -31.50,
                        ext = "ug"
                    }
                }
            },
            eficaz = {
                extension = "ug",
                antes = {
                    chz = 21.78,
                    chn = 11.06,
                    che = 9.946
                },
                despues = {
                    chz = 22.88,
                    chn = 10.12,
                    che = 9.266
                }
            },
            calibracion = {
                vertical = {
                    cuentas = {
                        max = 849398,
                        min = -859624
                    },
                    aceleracion = {
                        amp = 418.885
                    }
                },
                norte = {
                    cuentas = {
                        max = 864768,
                        min = -831078
                    },
                    aceleracion = {
                        amp = 415.662
                    }
                },
                este = {
                    cuentas = {
                        max = 837269,
                        min = -872932
                    },
                    aceleracion = {
                        amp = 419.179
                    }
                }
            }
        },
        aisladores = {
            offset = {
                antes = {
                    chz = {
                        max = 13.71,
                        min = 12.16,
                        ext = "mg"
                    },
                    chn = {
                        max = 15.96,
                        min = 15.65,
                        ext = "mg"
                    },
                    che = {
                        max = -8.674,
                        min = -8.986,
                        ext = "mg"
                    }
                },
                despues = {
                    chz = {
                        max = 626.5,
                        min = -650.5,
                        ext = "ug"
                    },
                    chn = {
                        max = 154.0,
                        min = -128.5,
                        ext = "ug"
                    },
                    che = {
                        max = 132.0,
                        min = -145.5,
                        ext = "ug"
                    }
                }
            },
            eficaz = {
                extension = "ug",
                antes = {
                    chz = 181.4,
                    chn = 40.65,
                    che = 42.62
                },
                despues = {
                    chz = 175.3,
                    chn = 40.57,
                    che = 41.29
                }
            },
            calibracion = {
                vertical = {
                    cuentas = {
                        max = 869501,
                        min = -829684
                    },
                    aceleracion = {
                        amp = 416.446
                    }
                },
                norte = {
                    cuentas = {
                        max = 869786,
                        min = -818497
                    },
                    aceleracion = {
                        amp = 413.799
                    }
                },
                este = {
                    cuentas = {
                        max = 816051,
                        min = -863226
                    },
                    aceleracion = {
                        amp = 411.599
                    }
                }
            }
        },
        azotea = {
            offset = {
                antes = {
                    chz = {
                        max = 2.145,
                        min = 1.417,
                        ext = "mg"
                    },
                    chn = {
                        max = 5.293,
                        min = 4.691,
                        ext = "mg"
                    },
                    che = {
                        max = -162.5,
                        min = -635.5,
                        ext = "ug"
                    }
                },
                despues = {
                    chz = {
                        max = 211.5,
                        min = -181.0,
                        ext = "ug"
                    },
                    chn = {
                        max = 273.0,
                        min = -285.5,
                        ext = "ug"
                    },
                    che = {
                        max = 409.4,
                        min = 409.0,
                        ext = "mg"
                    }
                }
            },
            eficaz = {
                extension = "ug",
                antes = {
                    chz = 64.21,
                    chn = 86.01,
                    che = 74.49
                },
                despues = {
                    chz = 59.60,
                    chn = 85.91,
                    che = 73.20
                }
            },
            calibracion = {
                vertical = {
                    cuentas = {
                        max = 865847,
                        min = -856546
                    },
                    aceleracion = {
                        amp = 422.182
                    }
                },
                norte = {
                    cuentas = {
                        max = 889300,
                        min = -866672
                    },
                    aceleracion = {
                        amp = 430.413
                    }
                },
                este = {
                    cuentas = {
                        max = 862311,
                        min = -861193
                    },
                    aceleracion = {
                        amp = 422.463
                    }
                }
            }
        }
    },
    dispositivos = {
        terreno = {
            interna = {
                memoria = memorias.uno,
                libre = 7.4,
                total = 7.4,
                extension = "GB"
            },
            externa = {
                memoria = memorias.tres,
                libre = 20.4,
                total = 29.0,
                extension = "GB"
            }
        },
        aisladores = {
            interna = {
                memoria = memorias.uno,
                libre = 7.4,
                total = 7.4,
                extension = "GB"
            },
            externa = {
                memoria = memorias.tres,
                libre = 17.1,
                total = 29.0,
                extension = "GB"
            }
        },
        azotea = {
            interna = {
                memoria = memorias.uno,
                libre = 7.4,
                total = 7.4,
                extension = "GB"
            },
            externa = {
                memoria = memorias.tres,
                libre = 15.9,
                total = 28.8,
                extension = "GB"
            }
        }
    },
    sistema = {
        terreno = {
            incertidumbre = 14.20,
            satelites = 15,
            latitud = 4.906754,
            longitud = 80.724508,
            altitud = 22
        },
        aisladores = {
            incertidumbre = 6.10,
            satelites = 15,
            latitud = 4.906238,
            longitud = 80.725662,
            altitud = 110
        },
        azotea = {
            incertidumbre = 8.10,
            satelites = 12,
            latitud = 4.906350,
            longitud = 80.725270,
            altitud = 102
        }
    }
}

function f.variables.fecha.muestra(fecha) -- 19/08/2026
    return string.format(
        "%02d/%02d/%04d",
        fecha.dia,
        fecha.mes,
        fecha.ano
    )
end

function f.variables.disponibilidad.codigo(estacion) -- ED.PL05N.__
    return string.format(
        "%s.%s.%s",
        f.variables.disponibilidad[estacion].station,
        f.variables.disponibilidad[estacion].code,
        f.variables.disponibilidad[estacion].location
    )
end

function f.variables.fecha.doy(fecha)
    local dias = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}

    if (fecha.ano % 4 == 0 and fecha.ano % 100 ~= 0) or (fecha.ano % 400 == 0) then
        dias[2] = 29
    end

    local resultado = fecha.dia

    for i = 1, fecha.mes - 1 do
        resultado = resultado + dias[i]
    end

    local formato = fecha.ano .. resultado

    return formato
end

function f.variables.fecha.dias_entre_fechas(fecha1, fecha2)
    -- Crear la tabla de tiempo para la fecha inicial (00:00:00)
    local t1 = os.time({
        day = tonumber(fecha1.dia),
        month = tonumber(fecha1.mes),
        year = tonumber(fecha1.ano),
        hour = 0,
        min = 0,
        sec = 0
    })

    -- Crear la tabla de tiempo para la fecha final (00:00:00)
    local t2 = os.time({
        day = tonumber(fecha2.dia),
        month = tonumber(fecha2.mes),
        year = tonumber(fecha2.ano),
        hour = 0,
        min = 0,
        sec = 0
    })

    -- Diferencia en segundos dividida por los segundos de un día (24 * 60 * 60)
    local diferencia_segundos = os.difftime(t2, t1)
    local dias = math.floor(diferencia_segundos / 86400)

    return dias
end

function f.buscar_pga_maximo(archivo)
    local resultado = {
        valor = -math.huge,
        evento = nil,
        referencia = nil,
        magnitud = nil,
        hora = nil,
        pgae = nil,
        pgan = nil,
        pgaz = nil
    }

    local file = io.open(archivo, "r")

    if not file then
        error("No se pudo abrir el archivo: " .. archivo)
    end

    -- Saltar cabecera
    file:read("*l")

    for linea in file:lines() do
        local evento, referencia, magnitud, hora, pgae, pgan, pgaz =
            linea:match("([^;]*);([^;]*);([^;]*);([^;]*);([^;]*);([^;]*);([^;]*)")

        pgae = tonumber(pgae)
        pgan = tonumber(pgan)
        pgaz = tonumber(pgaz)

        -- Máximo PGA de esta fila
        local pga = math.max(pgae, pgan, pgaz)

        -- ¿Es el mayor encontrado hasta ahora?
        if pga > resultado.valor then
            resultado.valor = pga
            resultado.evento = tonumber(evento)
            resultado.referencia = referencia
            resultado.magnitud = tonumber(magnitud)
            resultado.hora = hora

            resultado.pgae = pgae
            resultado.pgan = pgan
            resultado.pgaz = pgaz
        end
    end

    file:close()

    return resultado
end

return f
