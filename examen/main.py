import flet as ft

def main(page: ft.Page):
    page.title = "Examen Final - Registro de Participantes"
    page.padding = 20

    titulo = ft.Text(
        "Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    nombre = ft.TextField(
        label="Nombre completo"
    )

    correo = ft.TextField(
        label="Correo electrónico"
    )

    taller = ft.Dropdown(
        label="Taller de interés",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas")
        ]
    )

    texto_pago = ft.Text("Modalidad de pago:")

    modalidad_pago = ft.RadioGroup(
        value="Pago completo",
        content=ft.Row([
            ft.Radio(value="Pago completo", label="Pago completo"),
            ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
        ])
    )

    casilla = ft.Checkbox(
        label="Requiere computadora portátil",
        value=False
    )

    nivel_texto = ft.Text("Nivel: 1")

    def cambiar_nivel(e):
        nivel_texto.value = f"Nivel: {int(deslizador.value)}"
        page.update()

    deslizador = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        value=1,
        on_change=cambiar_nivel
    )

    resumen = ft.Text(
        "",
        size=16,
        color=ft.colors.BLUE_900
    )

    def mostrar_resumen(e):

        requiere = "Sí" if casilla.value else "No"

        resumen.value = f"""


Nombre: {nombre.value}

Email: {correo.value}

Taller: {taller.value}

Pago: {modalidad_pago.value}

Requiere Portátil: {requiere}

Nivel de Experiencia: {int(deslizador.value)}

--- Gracias por su registro ---
"""
        page.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        bgcolor=ft.colors.GREEN_400,
        on_click=mostrar_resumen
    )

    boton_centrado = ft.Row(
        [boton],
        alignment=ft.MainAxisAlignment.CENTER
    )

    page.add(
        ft.Column(
            [
                titulo,
                nombre,
                correo,
                taller,
                texto_pago,
                modalidad_pago,
                casilla,
                nivel_texto,
                deslizador,
                boton_centrado,
                resumen
            ],
            spacing=15
        )
    )

ft.app(target=main)