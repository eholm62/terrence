import urwid

import presets


# ----------------- Styling ---------------------------------------------------
PALETTE = [("focus", "standout", "")]


# ----------------- Status  Label ---------------------------------------------
status = urwid.Text("", align="left")


# ----------------- Preset List -----------------------------------------------
def on_select(button: urwid.Button, name: str) -> None:
    result: str = presets.load_preset(name)
    status.set_text(result)

names: list[str] = presets.get_names()
width = max([len(name) for name in names]) + 4

items = [
    urwid.Padding(
        urwid.AttrMap(urwid.Button(name, on_press=on_select, user_data=name),
                                None, focus_map="focus"),
        align="left", width=width
    )
    for name in names
]

preset_list = urwid.ListBox(urwid.SimpleFocusListWalker(items))


# ----------------- Frame -----------------------------------------------------
header = urwid.Text("Terrence \n"
                    + "Press q/Q to exit \n" 
                    + "Use arrow keys and Enter to select a preset \n", 
                    align="left")
frame = urwid.Frame(preset_list, header=header, footer=status)


# ----------------- Main Loop -------------------------------------------------
def handle_input(key):
    if key in ("q", "Q"):
        presets.unload()
        raise urwid.ExitMainLoop()

if __name__ == "__main__":
    urwid.MainLoop(frame, PALETTE,
        unhandled_input=handle_input
    ).run()
