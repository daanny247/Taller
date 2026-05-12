def main():
    # Usar .strip() y .capitalize() hace que el nombre se vea más limpio
    nombre = input("¿Cómo te llamas?: ").strip().capitalize()
    
    print(f"\nHola {nombre}, bienvenido a mi mundo")
    
    # He ajustado el margen del bloque de texto para que el arte ASCII 
    # no se mueva por la indentación de la función
    print("""
.----------------------------.

|\ /\ /\ /\ /\ /\ /\ /\ /|
| )( )( )( )( )( )( )( )( |
|( )( )( )( )( )( )( )( )|
| )( )( )( )( )( )( )( )( |
|( )( )( )( )( )( )( )( )|
| )( )( )( )( )( )( )( )( |
|( )( )( )( )( )( )( )( )|
| )( )( )( )( )( )( )( )( |
|( )( )( )( )( )( )( )( )|
| )( )( )( )( )( )( )( )( |
|/ \/ \/ \/ \/ \/ \/ \/ \|
'----------------------------'
    """)

if __name__ == "__main__":
    main()
