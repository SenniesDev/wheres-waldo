import win32gui

def callback(hwnd, extra):
    rect = win32gui.GetWindowRect(hwnd)
    x, y, w, h = rect
    w -= x 
    h -= y 
    print("Window %s:" % win32gui.GetWindowText(hwnd))
    print("\tLocation: (%d, %d)" % (x, y))
    print("\t    Size: (%d, %d)" % (w, h))

def main():
    win32gui.EnumWindows(callback, None)

if __name__ == '__main__':
    main()