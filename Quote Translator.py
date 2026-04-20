import flet as ft
 
quotes = {"English": "Do you like scary movies?","Spanish": "¿Te gustan las películas de terror?", "French": "Aimez-vous les films d'horreur ?"}
 
def main(page: ft.Page):
    page.title = "Quote Translator"
    page.window_width = 400
    page.window_height = 500
    page.bgcolor = "#8B0000"
 
    textodelQuote = ft.Text(quotes["English"],size=20,weight="bold",text_align="center", color="black" )
 
    def change_language(e):
        lenguajeSeleccionado = e.control.value
        textodelQuote.value = quotes[lenguajeSeleccionado]
        page.update()
 
    selectordeLenguaje = ft.RadioGroup(content=ft.Column([
                ft.Radio(value="English", label="English"),
                ft.Radio(value="Spanish", label="Spanish"),
                ft.Radio(value="French", label="French"), ]), value="English", on_change=change_language )
       
    image = ft.Image(src="images/ghostface.png",width=200, height=250,)
        
    page.add(ft.Column([ft.Text("Quote Translator", size=26, weight="bold"),image, textodelQuote,ft.Text("Select Language:", size=16),selectordeLenguaje],alignment=ft.MainAxisAlignment.CENTER,horizontal_alignment=ft.CrossAxisAlignment.CENTER,spacing=20))
  
ft.run(main)