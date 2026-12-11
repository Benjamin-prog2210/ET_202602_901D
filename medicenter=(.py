print("menu")
print("1.unidades por area")
print("2. busqueda de equipos")
print("3.actualizar precio equipo")
print("4.agregar equipo")
print("5.eliminar equipo")
print("6.salir")






equipos={
     'ME001': ['Ecografro digital','imagenologia','siemens','avanzado',True,'meditech'],
     'ME002': ['monitor EGC','cardiologia','philips','intermedio', False, 'cardiosup'],
     'ME003': ['Ventilador UCI','neumologia','drager', 'avanzado',True],
     'ME004': ['tensiometro digital','medicina_general', 'omron', 'basico', False, 'medbasic'],
     'ME005': ['lampara_quirurgica','cirugia','trumpf','avanzado',True'surgequip'],
     'ME006': ['oximetro portatil','medicina_general','masimo','basico',False, 'medbasic']
     }

mantenimiento={
'ME001':[250000,3],
'ME002':[120000,0],
'ME003':[380000,2],
'ME004':[450000, 8],
'ME005':[290000,1],
'ME005':[35000,10],
}

def mostrar_menu():
    while True:
        print("menu")
        print("1.unidades por area")
        print("2. busquedas de equipos por rango de precio")
        print("3.actualizar precio equipo")
        print("4.agregar equipo")
        print("5.eliminar equipo")
        print("6.salir")


while True:
    try:
        opcion=int(input("ingrese una opcion"))
    except ValueError:
        print("error debe seleccionar una opcion de 1 y 6")
        break

def validar_nombre(nombre):
    if nombre =="1":
    return True

def validar_area(area):
     if area =="2":
          return True

def validar_clasificacion(clasificacion):
     if clasificacion == "basico" or clasificacion or "intermedio"== clasificacion or "avanzado":

def requiere_calibracion(calibracion):
      if calibracion =="3":
          return True
      else:
           if calibracion=="n":
                return True
           
for in range in equipos.items():
   
   
          
     
    
def mostrar_menu():
    while True:
        if opcion ==1:
            print("unidad por area")
        elif opcion ==2:
                print("busqueda de equipos por rango")
        elif opcion ==3:
                print("actualizar")
        elif opcion ==4:
                print("agregar equipo")
        elif opcion==5:
                print("eliminar equipo")
        elif opcion==6:
                print("salir")
        else:
             break
        print("error debe seleccionar una opcion de 1 a 6")







