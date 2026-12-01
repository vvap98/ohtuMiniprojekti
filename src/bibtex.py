import tkinter as tk
from tkinter import filedialog

class Bibtex:

    def muodosta_bibtex(self, viitteet):
        bibtex_content = ""
        for viite in viitteet:
            bibtex_viite = f"@{viite.tyyppi}{{{viite.avain},\n"
            for kentta in viite.kentat:
                bibtex_viite += f"  {kentta} = {{{viite.kentat[kentta]}}},\n"

            bibtex_viite = bibtex_viite[:-2]
            bibtex_viite += "\n}\n\n"

            bibtex_content += bibtex_viite

        return bibtex_content

    def luo_bibtex(self, viitteet):
        content = self.muodosta_bibtex(viitteet)

        root = tk.Tk()
        root.withdraw()

        tiedostopolku = filedialog.asksaveasfilename(
            title="Save BibTeX File",
            defaultextension=".bib",
            initialfile="references.bib",
            filetypes=[("BibTeX files", "*.bib"), ("All files", "*.*")]
        )

        if tiedostopolku:
            with open(tiedostopolku, "w", encoding="utf-8") as file:
                file.write(content)
            print(f"Tallennettu: {tiedostopolku}")
        else:
            print("Tallennus peruutettu")
