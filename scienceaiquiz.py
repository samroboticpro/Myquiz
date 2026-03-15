Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> python
... import flet as ft
... 
... def main(page: ft.Page):
...     page.title = "Pro Science & AI Quiz"
...     page.theme_mode = ft.ThemeMode.DARK
...     page.window_width, page.window_height = 400, 700
...     page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
...     
...     questions = [
...         {"q": "What does 'AI' stand for?", "a": ["Artificial Intelligence", "Active Input", "Auto Index"], "c": 0},
...         {"q": "Red Planet?", "a": ["Venus", "Mars", "Saturn"], "c": 1},
...         {"q": "Computer Brain?", "a": ["RAM", "GPU", "CPU"], "c": 2},
...         {"q": "Water boils at?", "a": ["90°C", "100°C", "120°C"], "c": 1},
...         {"q": "Gas plants eat?", "a": ["Oxygen", "Nitrogen", "CO2"], "c": 2},
...         {"q": "AI Father?", "a": ["Musk", "Alan Turing", "Jobs"], "c": 1},
...         {"q": "Liquid metal?", "a": ["Iron", "Mercury", "Gold"], "c": 1},
...         {"q": "'ML' means?", "a": ["Machine Learning", "Main Link", "Logic"], "c": 0},
...         {"q": "Adult bones?", "a": ["206", "190", "215"], "c": 0},
...         {"q": "Hardest natural item?", "a": ["Gold", "Steel", "Diamond"], "c": 2},
...         {"q": "Chat AI?", "a": ["DeepBlue", "ChatGPT", "AlphaGo"], "c": 1},
...         {"q": "Closest star?", "a": ["Sun", "Proxima", "Sirius"], "c": 0},
...         {"q": "Gemini AI creator?", "a": ["Microsoft", "Google", "OpenAI"], "c": 1},
...         {"q": "Symbol for Gold?", "a": ["Ag", "Au", "Fe"], "c": 1},
...         {"q": "Our Galaxy?", "a": ["Andromeda", "Milky Way", "Orion"], "c": 1}
...     ]
...     
...     state = {"idx": 0, "score": 0}
... 
...     def check(ans):
...         if ans == questions[state["idx"]]["c"]: state["score"] += 1
...         state["idx"] += 1
...         if state["idx"] < len(questions): update()
...         else: finish()
... 
...     def update():
...         q = questions[state["idx"]]
...         txt.value = q["q"]
...         btns.controls = [ft.ElevatedButton(o, width=280, on_click=lambda e, i=i: check(i)) for i, o in enumerate(q["a"])]
        page.update()

    def finish():
        page.clean()
        page.add(ft.Text("Finished!", size=40, weight="bold"), 
                 ft.Text(f"Score: {state['score']}/15", size=25),
                 ft.ElevatedButton("Restart", on_click=lambda _: page.reload()))

    txt = ft.Text("", size=22, weight="bold", text_align="center")
    btns = ft.Column(horizontal_alignment="center")
    page.add(ft.Icon(ft.icons.SCIENCE, size=50, color="blue"), txt, btns)
    update()

