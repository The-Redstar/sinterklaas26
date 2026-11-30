try:
    from escpos.printer import Usb
except:
    from dummy import Usb

from time import sleep

class Printer:
    def __init__(self):
        self.printer = Usb(0x04b8,0x0202)
    def close(self):
        self.printer.close()
    def reset(self):
        self.printer.close()
        self.printer = Usb(0x04b8,0x0202)
    def print(self,page,attempts=-1):
        while attempts:
            try:
                self.printer.textln(page.strip())
                self.printer.cut()
            except Exception as e:
                print("!!!PRINTER PROBLEMS!!!",attempts)
                print(e)
                self.reset()
                sleep(0.5)
                attempts-=1
            else:
                break
    def print_smart(self,page):
        while True:
            try:
                page=page.strip()
                for c in page:
                    if c=="{":
                        self.printer.set(bold=True)
                    elif c=="}":
                        self.printer.set(bold=False)
                    else:
                        self.printer.text(c)
                self.printer.set(bold=False)
                self.printer.ln()
                self.printer.cut()
            except Exception as e:
                print("!!!PRINTER PROBLEMS!!! (smart)")
                print(e)
                self.reset()
                sleep(0.5)
            else:
                break

if __name__=="__main__":
    p = Printer()
    p.print("""
Hello World!
This is a simple print.
    """)
    p.print_smart("""
Hello {World}!

This printing mode supports {bold text} which is quite cool!

    """)
