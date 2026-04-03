#Paso 1: Definir el valor actual del Euro y Dolar con respecto al Peso Mexicano

tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.75

#Paso2: Solicitar al usuario el tipo de conversion (euro a mex o usd a mex)

tipo_conversion = input("Ingrese la moneda origen para la converison (EUR/USD): ")

#Paso3: Soliictar al usuario el monto a invertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

#Paso4: Realizar la conversion utilizando el tipo de cambio correspondiente
#Paso5: Mostrar el resultado de la conversion al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de EUR a MXN es: ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn 
    print("El resultado de la conversion de USD a MXN es: ", resultado)
else:
    print("No esta disponible este tipo de conversion actualmente.")