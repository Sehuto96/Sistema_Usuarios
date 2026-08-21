def validar_nombre(nombre):
    if not nombre.strip():  # Aqui se confirma que el usuario no deje el campo vacio
        raise ValueError("El nombre no puede estar vacío.")

    if len(nombre.strip()) < 3: # Debe tener mas de 3 caracteres 
        raise ValueError("El nombre debe tener al menos 3 caracteres.")  # Aqui se genera la excepcion

    return nombre.strip()


def validar_edad(edad):
    if edad < 18:
        raise ValueError("La edad debe ser de 18 años o más.")

    if edad > 100:
        raise ValueError("La edad no puede ser mayor de 100 años.")

    return edad