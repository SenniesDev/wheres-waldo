import gtk, pytgtk

window = gtk.Window()
screen = window.get_screen()
print(screen.get_width(), screen.get_height())