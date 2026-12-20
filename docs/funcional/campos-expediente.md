# Diccionario del expediente de cliente

Origen: backend/resources/intake-fields.json y ApplicationFields::validate. Fecha: 2 de diciembre de 2026.

El esquema contiene 72 campos heredados. No todos son una captura libre: city_id, team_id, promoter_id y ncliente se resuelven desde el contexto/backend. nCredito es un campo legado reservado y no es el monto ni el folio a capturar en el alta. amount_requested está prohibido en este formulario: pertenece a la solicitud de crédito.

Borrador: obligatorios curp, pNombre y aPaterno. Enviar: se añaden los marcados como requeridos, más condiciones especiales. Fecha de nacimiento y sexo deben ser consistentes con CURP. Los campos son cadenas en el contrato de captura; fechas usan AAAA-MM-DD, códigos postales cinco dígitos y montos el formato decimal validado. El HTML de la pantalla y la API no deben interpretarse como validación presencial de identidad.

## Datos Generales

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| fecha | fecha | date | Sí | Captura según formulario |
| city_id | oficina | select | No | Sucursal resuelta por backend |
| ncliente | Núm. Cliente | text | No | Folio generado por backend |
| nCredito | Núm. Credito | text | No | Reservado legacy; no capturar en alta |
| team_id | Nom. Grupo | select | Sí | Grupo seleccionado / validado |
| promoter_id | promotor | select | Sí | Promotor del grupo |

## Datos Solicitante

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| pNombre | Primer Nombre | text | Sí | Captura según formulario |
| sNombre | Segundo Nombre | text | No | Captura según formulario |
| aPaterno | Apellido Paterno | text | Sí | Captura según formulario |
| aMaterno | Apellido Materno | text | Sí | Captura según formulario |
| genero | Genero | select | Sí | Masculino = Masculino; Femenino = Femenino |
| fNacimiento | Fecha Nacimiento | date | Sí | Captura según formulario |
| lNacimiento | Lugar de Nacimiento | text | Sí | Captura según formulario |
| pais | Pais | text | Sí | Captura según formulario |
| nacionalidad | Nacionalidad | text | Sí | Captura según formulario |
| tidentificaion | Identificacion | text | Sí | Captura según formulario |
| rfc | R. F. C. | text | Sí | Captura según formulario |
| curp | C. U. R. P. | text | Sí | Captura según formulario |
| nIdentificacion | Núm. Identificacion | text | Sí | Captura según formulario |
| ecivil | Estado Civil | select | Sí | Soltero = Soltero; Casado = Casado; U. Libre = U. Libre; Divorciado = Divorciado; Padre Soltero = Padre Soltero |
| regimen | Regimen | select | Sí | Separación de Bienes = Separación de Bienes; Sociedad Conyugal = Sociedad Conyugal; Ninguno = Ninguno |
| nescolar | Nivel Escolar | select | Sí | Primaria = Primaria; Secundaria = Secundaria; Preparatoria = Preparatoria; Técnica = Técnica; Licenciatura = Licenciatura; Sin Estudios = Sin Estudios |
| oficio | oficio | text | Sí | Captura según formulario |

## Datos de Ubicación del Domicilio

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| dudcalle | Calle | text | Sí | Captura según formulario |
| dudne | Núm. Exterior | text | Sí | Captura según formulario |
| dudni | Núm. Interior | text | Sí | Captura según formulario |
| dudcolonia | Colonia | text | Sí | Captura según formulario |
| dudelegacion | Municipio | select | Sí | Captura según formulario |
| dudciudad | Ciudad | text | Sí | Captura según formulario |
| dudcp | C. P. | number | Sí | Captura según formulario |
| dudreferencia | Referencia | text | Sí | Captura según formulario |
| dudusotelefono | Telefono Tipo | select | Sí | Casa = Casa; Negocio = Negocio; Familiar = Familiar; Celular = Celular; Fax = Fax; Biper = Biper |
| dudtelefono | Núm. Telefono | number | Sí | Captura según formulario |
| dudrecidencia | Tipo Vivienda | select | Sí | Propia = Propia; Rentada = Rentada; Familiar = Familiar |

## Datos de la Familia y Conyugue

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| dfnombre | nombre y apellido del Conyugue | text | No | Captura según formulario |
| dftrtabaja | Trabaja Actualmente | select | No | 0 = No; 1 = Si |
| dfcocupacion | Ocupacion | select | No | Comerciante = Comerciante; Empresario = Empresario; Empleado = Empleado; Jubilado = Jubilado; Desempleado = Desempleado; Hogar = Hogar |
| dfchijos | Núm. Hijos | number | Sí | Captura según formulario |
| dfcdeconomicos | Dependientes Económicos | number | Sí | Captura según formulario |

## Datos de la Situación Económica del Solicitante

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| dseactividad | Actividad Económica | text | Sí | Captura según formulario |
| dseofinggresos | Ocupacion | select | Sí | Abal = Abal; Apoyo Familiar = Apoyo Familiar; Negocio = Negocio; Jubilado = Jubilado; Envio de Dinero = Envio de Dinero; Otro = Otro |
| dseihogar | Ingresos al Hogar | number | Sí | Captura según formulario |
| dsenphabitan | Núm. Personas que habitan | number | Sí | Captura según formulario |
| dseccvivienda | Cuantas Habitaciones Tiene | number | Sí | Captura según formulario |
| desmaterial | Material de la Vivienda | select | Sí | Tierra Aplanado = Tierra Aplanado; Acabados = Acabados (loza, ceramica, Marmol); Cemento = Cemento |

## Referencia Familiar

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| rfNombre | Nombre Completo | text | Sí | Captura según formulario |
| rfParentesco | Parentesco | text | Sí | Captura según formulario |
| rfTelefono | Telefono | number | Sí | Captura según formulario |
| rfDomicilio | Domicilio | text | Sí | Captura según formulario |
| rfcp | C. P. | number | Sí | Captura según formulario |
| rfOcupacion | Ocupacion | text | Sí | Captura según formulario |
| rfLTrabajo | Lugar de Trabajo | text | Sí | Captura según formulario |

## Referencia Personal

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| rpNombre | Nombre Completo | text | Sí | Captura según formulario |
| rpParentesco | Parentesco | text | Sí | Captura según formulario |
| rpTelefono | Telefono | number | Sí | Captura según formulario |
| rpDomicilio | Domicilio | text | Sí | Captura según formulario |
| rpcp | C. P. | number | Sí | Captura según formulario |
| rpOcupacion | Ocupacion | text | Sí | Captura según formulario |
| rpLTrabajo | Lugar de Trabajo | text | Sí | Captura según formulario |

## Actualemente Tiene Creditos Vigentes

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| nempresa | Nombre de la Empresa de Credito | text | No | Captura según formulario |
| fechaini | Fecha inicio Credito | date | No | Captura según formulario |
| fechafin | Fecha Fin Credito | date | No | Captura según formulario |
| total | total | number | No | Captura según formulario |
| nempresa2 | Nombre de la Empresa de Credito | text | No | Captura según formulario |
| fechaini2 | Fecha Inicio Credito | date | No | Captura según formulario |
| fechafin2 | Fecha Fin Credito | date | No | Captura según formulario |
| total2 | total | number | No | Captura según formulario |

## Información Importante al Solicitante

| Campo técnico | Etiqueta | Control | Requerido al enviar | Origen / opciones |
|---|---|---|---|---|
| tfdirectivos | Tiene Familiares que Ocupen Puestos Directivos en la Empresa? | select | No | 0 = No; 1 = Si |
| dNombre | Ocupa usted o algun familiar puesto de alto nivel en el servicio publico? | select | No | 0 = No; 1 = Si |
| ocupuesto | Nombre Completo | text | No | Captura según formulario |
| dNombre2 | Nombre Completo | text | No | Captura según formulario |
| Observaciones | Observaciones | text | No | Captura según formulario |

## Reglas adicionales del validador

- Observaciones: hasta 10,000 caracteres; otros campos del esquema hasta 500 según ApplicationFields.
- dfchijos, dfcdeconomicos y dsenphabitan: entre uno y tres dígitos.
- dseihogar, dseccvivienda, total y total2: hasta ocho dígitos enteros y dos decimales.
- dudcp, rfcp y rpcp: exactamente cinco dígitos.
- ocupuesto se exige al enviar si tfdirectivos=1; dNombre2 si dNombre=1.
- Opciones: solo valores admitidos por el catálogo correspondiente; no enviar su etiqueta como valor salvo que coincida.
- El guardado añade revisión/versiones del expediente y valida versión de cliente antes de editar una identidad existente.
