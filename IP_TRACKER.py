import flet as ft
import requests
import urllib.parse

def main(page: ft.Page):
    page.title = "Rastreador de ISP"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 400
    page.window_height = 600

    def buscar_ip(e):
        ip = txt_ip.value
        if not ip:
            lbl_resultado.value = "Por favor, digite um IP."
            page.update()
            return

        lbl_resultado.value = "Buscando..."
        btn_google.visible = False
        btn_maps.visible = False
        page.update()

        try:
            headers = {'User-Agent': 'python-requests/1.0'}
            response = requests.get(f"https://ipapi.co/{ip}/json/", headers=headers, timeout=5)
            data = response.json()
            
            if 'error' in data:
                lbl_resultado.value = "IP Inválido ou Privado."
            else:
                isp_nome = data.get('org', 'Desconhecido')
                cidade = data.get('city', '')
                termo_busca = f"{isp_nome} {cidade}"
                termo_url = urllib.parse.quote_plus(termo_busca)

                lbl_resultado.value = f"Alvo Encontrado:\n{termo_busca}"
                
                btn_google.url = f"https://www.google.com/search?q={termo_url}"
                btn_maps.url = f"https://www.google.com/maps/search/{termo_url}"
                
                btn_google.visible = True
                btn_maps.visible = True

        except Exception as ex:
            lbl_resultado.value = f"Erro de conexão: {ex}"
        
        page.update()

    icone = ft.Icon(name="location_searching", size=50, color="blue")
    
    txt_ip = ft.TextField(label="Digite o IPv4", width=250, text_align=ft.TextAlign.CENTER)
    btn_acao = ft.ElevatedButton(text="RASTREAR", on_click=buscar_ip)
    lbl_resultado = ft.Text(value="", size=16, weight="bold", text_align=ft.TextAlign.CENTER)
    
    btn_google = ft.ElevatedButton("Pesquisar no Google", url="", visible=False)
    btn_maps = ft.ElevatedButton("Localização", url="", visible=False)

    page.add(
        ft.Column(
            [
                icone,
                txt_ip,
                btn_acao,
                ft.Divider(),
                lbl_resultado,
                btn_google,
                btn_maps
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(target=main)