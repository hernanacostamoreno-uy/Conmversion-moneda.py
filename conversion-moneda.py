#Paso 1 definir valor actual del euro y dolar con respecto al peso mxn


tipo_de_cambio_eur_a_mxn = 23.70
tipo_de_cambio_usd_a_mxn = 20.75


#Paso 2: Solicitar al usuario el tipo de conversion (EURP A MXN o Dólar a Mex)

tipo_conversion = input("Ingrese la moneda de origen para la conversion (EUR/USD): ")


#Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

   
#Paso 4: Realizar la conversion utilizando el tipo de cambio correspondiente
#Paso 5: Mostrar el resultado al usuario 


if tipo_conversion.upper() =="EUR":
    resultado = monto_a_convertir * tipo_de_cambio_eur_a_mxn
    print("El resultado de la conversión de EUR a MXN es:" , resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_de_cambio_usd_a_mxn
    print("El resultado de la conversión de USD a MXN es:" , resultado)
else:
    print("No esta disponible este tipo de conversión actualmente")
