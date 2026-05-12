# PROTOTIPO DE GESTION AUTOMATIZADO 
productos = []
stock = []
precio = []

opcion = 0

while opcion != 4:
    print("----------- MENU -------")
    print("1. REGISTRAR PRODUCTO")
    print("2. ACTUALIZAR STOCK")
    print("3. MOSTRAR INVENTARIO")
    print("4. SALIR")


    while True:
        try:
         opcion = int(input("Ingrese una opción: "))
         if  1 <= opcion <=4 :
              break
         else :
           print ("OPCION NO VALIDA")

    
        except ValueError:
            print ("PORFAVOR INGRESE LAS OPCIONES ESTABLECIDAD (1,2,3,4)")
 

    match opcion:
        case 1:
            nombre = input("Ingrese el nombre del producto: ")
            cantidad = int(input("Ingrese la cantidad : "))
            costo = float(input("Ingrese el valor del producto: "))

            productos.append(nombre)
            stock.append(cantidad)
            precio.append(costo)

            print("PRODUCTO REGISTRADO CORRECTAMENTE")

        case 2:
            buscar = input("PORFAVOR ,INGRESE NOMBRE DEL PRODUCTO A BUSCAR: ")
            encontrado = False

            for j in range(len(productos)):
                if productos[j] == buscar:
                    nueva_cantidad = int(input("INGRESE CANTIDAD ACTUALIZADA: "))
                    nuevo_precio = float(input("INGRESE EL PRECIO ACTUALIZADO: "))

                    stock[j] = nueva_cantidad
                    precio[j] = nuevo_precio

                    encontrado = True
                    print("PRODUCTO ACTUALIZADO")

            if not encontrado:
                print("PRODUCTO NO ENCONTRADO")

        case 3:
            print("----------- INVENTARIO -------")
            print ("      PRODUCTO      |    STOCK    |  PRECIO")

            for j in range(len(productos)):
                print(
                    productos[j],
                    "  | Stock:", stock[j],
                    "  | Precio:", precio[j])
            
        case 4:
            print("SALIENDO DEL SISTEMA")

        case _:
            print("OPCIÓN INVÁLIDA")