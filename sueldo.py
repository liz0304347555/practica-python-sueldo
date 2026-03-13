# Programa para calcular el sueldo neto de un empleado

# porcentajes usados (según investigación)
TSS = 0.0591      # seguridad social 5.91%
ISR = 0.15        # impuesto sobre la renta 15% (simplificado)
BONO = 0.10       # bonificación 10%

# pedir datos al usuario
sueldo_bruto = float(input("Ingrese el sueldo bruto: "))
otros_descuentos = float(input("Ingrese otros descuentos: "))

# verificar que el sueldo sea válido
if sueldo_bruto <= 0:
    print("El sueldo debe ser mayor que 0")
else:

    # cálculos
    descuento_tss = sueldo_bruto * TSS
    descuento_isr = sueldo_bruto * ISR
    bonificacion = sueldo_bruto * BONO

    sueldo_neto = sueldo_bruto - descuento_tss - descuento_isr - otros_descuentos + bonificacion

    # mostrar resultados
    print("\n--- Resultados ---")
    print("Sueldo bruto:", sueldo_bruto)
    print("Descuento TSS:", descuento_tss)
    print("Descuento ISR:", descuento_isr)
    print("Otros descuentos:", otros_descuentos)
    print("Bonificación:", bonificacion)
    print("Sueldo neto:", sueldo_neto)