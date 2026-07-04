import keyboard

print("Press 'R', to try reconstruct V2\n!")

def on_press():
    print("RECONSTRUCT WHAT! THERE IS NOTHING LEFT!\n")


keyboard.add_hotkey('r', on_press)

keyboard.wait('esc')
